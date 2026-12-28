using System.Text.Json;
using AvatarWorld.Core.Avatar;

if (args.Length == 1 && args[0] == "--self-test")
{
    AuditTests.Run();
    return 0;
}
if (args.Length != 2)
{
    Console.Error.WriteLine("Usage: Audit <drops.json> <adult-clothing-manifest.json>");
    return 2;
}
using var drops = JsonDocument.Parse(File.ReadAllText(args[0]));
using var manifest = JsonDocument.Parse(File.ReadAllText(args[1]));
string Id(JsonElement element) => element.GetString() is string id && id.Length > 0
    ? id : throw new InvalidDataException("Missing/empty item ID");
var dropIds = drops.RootElement.GetProperty("stores").EnumerateArray()
    .SelectMany(store => store.GetProperty("drops").EnumerateArray())
    .SelectMany(drop => drop.GetProperty("items").EnumerateArray())
    .Select(Id);
var manifestIds = manifest.RootElement.GetProperty("items").EnumerateArray()
    .Select(item => Id(item.GetProperty("id")));
var report = DropAudit.Classify(dropIds, manifestIds);
Console.WriteLine(JsonSerializer.Serialize(report, new JsonSerializerOptions
{
    WriteIndented = true,
    PropertyNamingPolicy = JsonNamingPolicy.CamelCase
}));
return 0;

record CoverageReport(
    string Scope,
    int Total,
    int InAdultManifest,
    string[] AdultManifestAndCatalog,
    string[] AdultManifestOnly,
    string[] AdultCatalogWithoutManifest,
    string[] AbsentFromAdultManifestAndCatalog,
    string[] ToddlerCatalogCandidates,
    string[] BabyCatalogCandidates);

static class DropAudit
{
    static HashSet<string> Options(AvatarKind kind) => AvatarCatalog.Options(kind)
        .Where(pair => AvatarCatalog.IsEditable(kind, pair.Key))
        .SelectMany(pair => pair.Value)
        .ToHashSet(StringComparer.Ordinal);

    public static CoverageReport Classify(IEnumerable<string> dropIds, IEnumerable<string> adultManifestIds)
    {
        var ids = dropIds.Distinct(StringComparer.Ordinal).OrderBy(id => id, StringComparer.Ordinal).ToArray();
        var manifest = adultManifestIds.ToHashSet(StringComparer.Ordinal);
        var adult = Options(AvatarKind.Adult);
        var toddler = Options(AvatarKind.Toddler);
        var baby = Options(AvatarKind.Baby);
        return new CoverageReport(
            "static_manifest_and_editable_catalog_only",
            ids.Length,
            ids.Count(manifest.Contains),
            ids.Where(id => manifest.Contains(id) && adult.Contains(id)).ToArray(),
            ids.Where(id => manifest.Contains(id) && !adult.Contains(id)).ToArray(),
            ids.Where(id => !manifest.Contains(id) && adult.Contains(id)).ToArray(),
            ids.Where(id => !manifest.Contains(id) && !adult.Contains(id)).ToArray(),
            ids.Where(toddler.Contains).ToArray(),
            ids.Where(baby.Contains).ToArray());
    }
}
