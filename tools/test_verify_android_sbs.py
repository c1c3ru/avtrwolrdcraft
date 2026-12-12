import unittest

from verify_android_sbs import verify


BADGING = "\n".join([
    "package: name='com.c1c3ru.avatarworldoffline.sbs' versionCode='1'",
    "sdkVersion:'26'",
    "application-label:'Avatar World (teste)'",
])
ENTRIES = {"AndroidManifest.xml", "lib/arm64-v8a/libil2cpp.so"}


class VerifyAndroidSbsTests(unittest.TestCase):
    def test_accepts_delivery_manifest(self):
        verify(BADGING, ENTRIES)

    def test_rejects_development_and_other_identifiers(self):
        with self.assertRaisesRegex(ValueError, "non-debuggable"):
            verify(BADGING + "\napplication-debuggable", ENTRIES)
        for package in ("com.pazugames.avatarworld", "com.c1c3ru.avatarworldoffline.sbs.old"):
            with self.subTest(package=package), self.assertRaisesRegex(ValueError, "package"):
                verify(BADGING.replace("com.c1c3ru.avatarworldoffline.sbs", package), ENTRIES)

    def test_rejects_sdk_and_label_mismatch(self):
        for expected, wrong, error in (("26", "24", "minSdk"), ("(teste)", "(offline)", "label")):
            with self.subTest(error=error), self.assertRaisesRegex(ValueError, error):
                verify(BADGING.replace(expected, wrong), ENTRIES)

    def test_rejects_missing_manifest_and_native_code(self):
        with self.assertRaisesRegex(ValueError, "AndroidManifest.xml, ARM64 IL2CPP"):
            verify(BADGING, set())
