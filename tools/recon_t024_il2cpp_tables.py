"""Shared readers for the T024 rebuilds (#187): global-metadata.dat v31 tables
and the IL2CPP registration structs in libil2cpp.so.

Everything comes from the two pinned files. Pointers in the registration
structs are resolved through the R_AARCH64_RELATIVE relocations of
`.rela.dyn` (recon_eh_tables.EhReader.relative).
"""
from pathlib import Path
import struct

import numpy as np

import recon_eh_tables as eh

# Il2CppGlobalMetadataHeader v31: (offset, size) pairs after sanity + version.
HEADER = ["stringLiteral", "stringLiteralData", "string", "events", "properties", "methods",
          "parameterDefaultValues", "fieldDefaultValues", "fieldAndParameterDefaultValueData",
          "fieldMarshaledSizes", "parameters", "fields", "genericParameters", "genericParameterConstraints",
          "genericContainers", "nestedTypes", "interfaces", "vtableMethods", "interfaceOffsets",
          "typeDefinitions", "images", "assemblies", "fieldRefs", "referencedAssemblies", "attributeData",
          "attributeDataRange", "unresolvedIndirectCallParameterTypes",
          "unresolvedIndirectCallParameterRanges", "windowsRuntimeTypeNames", "windowsRuntimeStrings",
          "exportedTypeDefinitions"]
TYPEDEF_SIZE = 88
METHODDEF_SIZE = 36
USAGE_NAMES = {0: "invalid", 1: "TypeInfo", 2: "Il2CppType", 3: "MethodDef", 4: "FieldInfo", 5: "StringLiteral",
               6: "MethodRef", 7: "FieldRva"}

# Il2CppMetadataRegistration (v31): count/pointer pairs, in this order.
METADATA_REGISTRATION = ["genericClasses", "genericInsts", "genericMethodTable", "types", "methodSpecs",
                         "fieldOffsets", "typeDefinitionsSizes", "metadataUsages"]


class Metadata:
    def __init__(self, path):
        self.data = Path(path).read_bytes()
        sanity, version = struct.unpack_from("<Ii", self.data, 0)
        if (sanity, version) != (0xFAB11BAF, 31):
            raise ValueError(f"unexpected metadata header {sanity:#x} v{version}")
        self.tables = {name: struct.unpack_from("<ii", self.data, 8 + 8 * k) for k, name in enumerate(HEADER)}
        self.typedef_count = self.tables["typeDefinitions"][1] // TYPEDEF_SIZE
        self.method_count = self.tables["methods"][1] // METHODDEF_SIZE
        self._names = None

    def string(self, index):
        base = self.tables["string"][0]
        end = self.data.index(b"\0", base + index)
        return self.data[base + index:end].decode("utf-8", errors="replace")

    def int32_table(self, name):
        off, size = self.tables[name]
        return np.frombuffer(self.data[off:off + size], dtype="<i4")

    def uint32_table(self, name):
        off, size = self.tables[name]
        return np.frombuffer(self.data[off:off + size], dtype="<u4")

    def typedef(self, t):
        """The fields of Il2CppTypeDefinition the rebuilds use."""
        b = self.tables["typeDefinitions"][0] + t * TYPEDEF_SIZE
        ints = struct.unpack_from("<16i", self.data, b)
        shorts = struct.unpack_from("<8H", self.data, b + 64)
        token = struct.unpack_from("<I", self.data, b + 84)[0]
        return {"name_index": ints[0], "namespace_index": ints[1], "byval_type_index": ints[2],
                "declaring_type_index": ints[3], "parent_index": ints[4], "generic_container_index": ints[6],
                "method_start": ints[9], "nested_types_start": ints[12], "interfaces_start": ints[13],
                "vtable_start": ints[14], "interface_offsets_start": ints[15],
                "method_count": shorts[0], "nested_type_count": shorts[4], "vtable_count": shorts[5],
                "interfaces_count": shorts[6], "interface_offsets_count": shorts[7], "token": token}

    def method(self, m):
        b = self.tables["methods"][0] + m * METHODDEF_SIZE
        ints = struct.unpack_from("<7i", self.data, b)
        shorts = struct.unpack_from("<4H", self.data, b + 28)
        return {"name": self.string(ints[0]), "declaring_type": ints[1], "generic_container_index": ints[5],
                "token": ints[6], "slot": shorts[2], "parameter_count": shorts[3]}

    def type_names(self):
        """typedef index -> full .NET name: namespace of the outermost type,
        then the declaring chain joined with '+', from the nestedTypes table."""
        if self._names is not None:
            return self._names
        nested = self.int32_table("nestedTypes")
        parent = {}
        rows = [self.typedef(t) for t in range(self.typedef_count)]
        for t, row in enumerate(rows):
            for k in range(row["nested_type_count"]):
                parent[int(nested[row["nested_types_start"] + k])] = t
        names = []
        for t, row in enumerate(rows):
            chain, cur = [self.string(row["name_index"])], t
            while cur in parent:
                cur = parent[cur]
                chain.append(self.string(rows[cur]["name_index"]))
            ns = self.string(rows[cur]["namespace_index"])
            name = "+".join(reversed(chain))
            names.append(f"{ns}.{name}" if ns else name)
        self._names = names
        self.nested_parent = parent
        return names


def decode_usage(encoded):
    """vtableMethods / metadata usage token -> (usage tag, index)."""
    return int(encoded) >> 29, (int(encoded) & 0x1FFFFFFF) >> 1


class Registration:
    """Il2CppMetadataRegistration and Il2CppCodeRegistration located in the
    binary by their counts."""

    def __init__(self, binary, metadata_counts):
        self.b = binary
        self.reader = eh.EhReader(binary)
        self.rel = self.reader.relative()
        self.metadata = self._find_metadata_registration(metadata_counts)

    def _find_metadata_registration(self, counts):
        want = [counts[k] for k in METADATA_REGISTRATION if k in counts]
        first = METADATA_REGISTRATION[0]
        hits = []
        for vaddr, off, size, exe in self.b.segs:
            if exe:
                continue
            words = np.frombuffer(self.b.data[off:off + size - size % 8], dtype="<u8")
            for h in np.nonzero(words == counts[first])[0]:
                h = int(h)
                if h + 2 * len(METADATA_REGISTRATION) > len(words):
                    continue
                got = [int(words[h + 2 * k]) for k in range(len(METADATA_REGISTRATION))]
                if all(got[k] == counts[name] for k, name in enumerate(METADATA_REGISTRATION) if name in counts):
                    hits.append(vaddr + 8 * h)
        if len(hits) != 1:
            raise ValueError(f"MetadataRegistration not unique: {[hex(h) for h in hits]} for {want}")
        base = hits[0]
        out = {"address": base}
        for k, name in enumerate(METADATA_REGISTRATION):
            count = struct.unpack("<Q", self.b.read(base + 16 * k, 8))[0]
            out[name] = {"count": count, "pointer": self.rel.get(base + 16 * k + 8)}
        return out

    def method_specs(self):
        """Il2CppMethodSpec[]: (methodDefinitionIndex, classIndexIndex, methodIndexIndex)."""
        t = self.metadata["methodSpecs"]
        raw = self.b.read(t["pointer"], 12 * t["count"])
        return np.frombuffer(raw, dtype="<i4").reshape(-1, 3)

    def pointer_array(self, name):
        """The relocated pointers of a pointer array (0 where null)."""
        t = self.metadata[name]
        return [self.rel.get(t["pointer"] + 8 * k, 0) for k in range(t["count"])]
