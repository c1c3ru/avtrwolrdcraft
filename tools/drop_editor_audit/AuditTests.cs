using AvatarWorld.Core.Avatar;

static class AuditTests
{
    static void Check(bool condition, string message)
    {
        if (!condition) throw new Exception(message);
    }

    public static void Run()
    {
        var result = DropAudit.Classify(
            new[] { "shirt_formal_1", "shirt_formal_1", "jacket_special_207", "missing_test_id", "shirt_formal_2" },
            new[] { "shirt_formal_1", "jacket_special_207" });
        Check(result.Total == 4 && result.InAdultManifest == 2, "unique id partition");
        Check(result.AdultManifestAndCatalog.SequenceEqual(new[] { "shirt_formal_1" }), "adult match");
        Check(result.AdultManifestOnly.SequenceEqual(new[] { "jacket_special_207" }), "manifest-only must not count as option");
        Check(result.AdultCatalogWithoutManifest.SequenceEqual(new[] { "shirt_formal_2" }), "option without manifest");
        Check(result.AbsentFromAdultManifestAndCatalog.SequenceEqual(new[] { "missing_test_id" }), "absent");
        var toddlerId = AvatarCatalog.Options(AvatarKind.Toddler)[AvatarCatalog.CategoryHair].First();
        var child = DropAudit.Classify(new[] { toddlerId }, Array.Empty<string>());
        Check(child.ToddlerCatalogCandidates.Contains(toddlerId), "toddler option");
        var empty = DropAudit.Classify(Array.Empty<string>(), Array.Empty<string>());
        Check(empty.Total == 0 && empty.AdultManifestAndCatalog.Length == 0, "empty input");
        Console.WriteLine("7 checks passed, 0 failed");
    }
}
