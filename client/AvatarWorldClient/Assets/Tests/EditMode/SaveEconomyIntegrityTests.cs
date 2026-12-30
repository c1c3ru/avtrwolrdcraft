using System;
using System.IO;
using AvatarWorld.Core.Economy;
using AvatarWorld.Runtime;
using NUnit.Framework;

namespace AvatarWorld.Core.Tests
{
    public class SaveEconomyIntegrityTests
    {
        static void WithFile(Action<string> test)
        {
            var dir = Path.Combine(Path.GetTempPath(), "aw_economy_" + Guid.NewGuid().ToString("N"));
            Directory.CreateDirectory(dir);
            try { test(Path.Combine(dir, "state.json")); }
            finally { Directory.Delete(dir, true); }
        }

        static PlayerState ValidState(int balance)
        {
            var state = PlayerState.CreateNew(balance);
            state.Claims.Add(new ClaimCount { ItemGuid = "local-test", Count = 1 });
            state.Ledger.Add(new TransactionRecord { TransactionId = "test-tx", ItemGuid = "local-test",
                PazuCurrencyDelta = -5, Reason = "claim" });
            return state;
        }

        static void RecoversWholePrevious(string malformed)
        {
            WithFile(path =>
            {
                var store = new SaveStore(path);
                store.Save(ValidState(25));
                store.Save(ValidState(20));
                var backup = File.ReadAllText(path + ".previous");
                File.WriteAllText(path, malformed);
                var recovered = store.LoadOrCreate(0);
                Assert.AreEqual(25, recovered.PazuCurrency);
                Assert.AreEqual(1, recovered.GetClaimCount("local-test"));
                Assert.AreEqual(1, recovered.Ledger.Count);
                Assert.AreEqual("test-tx", recovered.Ledger[0].TransactionId);
                Assert.AreEqual(malformed, File.ReadAllText(path + ".corrupt"));
                Assert.AreEqual(backup, File.ReadAllText(path));
                Assert.AreEqual(backup, File.ReadAllText(path + ".previous"));
            });
        }

        [Test]
        public void MalformedClaimCollectionsRecoverInsteadOfBypassingLimits()
        {
            foreach (var claims in new[] { "null", "[null]", "[{\"ItemGuid\":\"\",\"Count\":1}]",
                "[{\"ItemGuid\":\"x\",\"Count\":-1}]",
                "[{\"ItemGuid\":\"x\",\"Count\":1},{\"ItemGuid\":\"x\",\"Count\":2}]" })
                RecoversWholePrevious("{\"PazuCurrency\":100,\"Claims\":" + claims + ",\"Ledger\":[]}");
        }

        [Test]
        public void MalformedLedgerCollectionsRecoverWholePrevious()
        {
            foreach (var ledger in new[] { "null", "[null]", "[{}]" })
                RecoversWholePrevious("{\"PazuCurrency\":100,\"Claims\":[],\"Ledger\":" + ledger + "}");
        }

        [Test]
        public void InvalidSaveDoesNotReplaceCommittedCopies()
        {
            WithFile(path =>
            {
                var store = new SaveStore(path);
                store.Save(ValidState(60));
                store.Save(ValidState(50));
                var primary = File.ReadAllText(path);
                var previous = File.ReadAllText(path + ".previous");
                foreach (Action<PlayerState> corrupt in new Action<PlayerState>[] {
                    s => s.Claims = null, s => s.Claims.Add(null),
                    s => s.Claims.Add(new ClaimCount { ItemGuid = "local-test", Count = 2 }),
                    s => s.Claims[0].Count = -1, s => s.Ledger = null, s => s.Ledger.Add(null),
                    s => s.Ledger[0].TransactionId = "", s => s.PazuCurrency = -1,
                })
                {
                    var state = ValidState(40);
                    corrupt(state);
                    bool rejected = false;
                    try { store.Save(state); }
                    catch (ArgumentException) { rejected = true; }
                    Assert.IsTrue(rejected);
                    Assert.AreEqual(primary, File.ReadAllText(path));
                    Assert.AreEqual(previous, File.ReadAllText(path + ".previous"));
                    Assert.IsFalse(File.Exists(path + ".tmp"));
                }
            });
        }

        [Test]
        public void LegacySaveWithoutCollectionFieldsKeepsBalance()
        {
            WithFile(path =>
            {
                File.WriteAllText(path, "{\"PazuCurrency\":77,\"LoyaltyPoints\":2}");
                var state = new SaveStore(path).LoadOrCreate(0);
                Assert.AreEqual(77, state.PazuCurrency);
                Assert.AreEqual(2, state.LoyaltyPoints);
                Assert.AreEqual(0, state.Claims.Count);
                Assert.AreEqual(0, state.Ledger.Count);
            });
        }

        static void ExpectStorageFailure(Action action)
        {
            bool failed = false;
            try { action(); }
            catch (Exception e) when (e is IOException || e is UnauthorizedAccessException)
            { failed = true; }
            Assert.IsTrue(failed);
        }

        [Test]
        public void FailedResetStagingPreservesBothCommittedVersions()
        {
            WithFile(path =>
            {
                var store = new SaveStore(path);
                store.Save(ValidState(70));
                store.Save(ValidState(60));
                var primary = File.ReadAllText(path);
                var previous = File.ReadAllText(path + ".previous");
                Directory.CreateDirectory(path + ".tmp");
                ExpectStorageFailure(() => store.ResetToNewAndSave(10));
                Assert.IsTrue(File.Exists(path));
                Assert.IsTrue(File.Exists(path + ".previous"));
                Assert.AreEqual(primary, File.ReadAllText(path));
                Assert.AreEqual(previous, File.ReadAllText(path + ".previous"));
                Assert.AreEqual(60, store.LoadOrCreate(0).PazuCurrency);
            });
        }

        [Test]
        public void FailedResetPublicationRestoresPreviousWithoutDeletingPrimary()
        {
            WithFile(path =>
            {
                var store = new SaveStore(path);
                store.Save(ValidState(70));
                store.Save(ValidState(60));
                var primary = File.ReadAllText(path);
                var previous = File.ReadAllText(path + ".previous");
                Directory.CreateDirectory(path + ".before-reset");
                ExpectStorageFailure(() => store.ResetToNewAndSave(10));
                Assert.AreEqual(primary, File.ReadAllText(path));
                Assert.AreEqual(previous, File.ReadAllText(path + ".previous"));
                Assert.AreEqual(0, Directory.GetFiles(Path.GetDirectoryName(path), "*.reset-*").Length);
            });
        }

        [Test]
        public void FailedResetWithoutPrimaryPreservesOrphanPrevious()
        {
            WithFile(path =>
            {
                var store = new SaveStore(path);
                var backup = new SaveStore(path + ".previous");
                backup.Save(ValidState(70));
                var previous = File.ReadAllText(path + ".previous");
                Directory.CreateDirectory(path);
                ExpectStorageFailure(() => store.ResetToNewAndSave(10));
                Assert.IsTrue(File.Exists(path + ".previous"));
                Assert.AreEqual(previous, File.ReadAllText(path + ".previous"));
                Assert.IsFalse(File.Exists(path + ".tmp"));
            });
        }

        [Test]
        public void SuccessfulResetKeepsManualBackupButNeverRestoresOldProgress()
        {
            WithFile(path =>
            {
                var store = new SaveStore(path);
                store.Save(ValidState(70));
                store.Save(ValidState(60));
                var prior = File.ReadAllText(path);
                File.WriteAllText(path + ".before-reset", "older backup");
                store.ResetToNewAndSave(10);
                Assert.AreEqual(prior, File.ReadAllText(path + ".before-reset"));
                Assert.IsFalse(File.Exists(path + ".previous"));
                Assert.IsFalse(File.Exists(path + ".tmp"));
                Assert.AreEqual(0, Directory.GetFiles(Path.GetDirectoryName(path), "*.reset-*").Length);
                var state = store.LoadOrCreate(0);
                Assert.AreEqual(10, state.PazuCurrency);
                Assert.AreEqual(0, state.Claims.Count);
                Assert.AreEqual(0, state.Ledger.Count);
                File.WriteAllText(path, "broken");
                Assert.AreEqual(10, store.LoadOrCreate(10).PazuCurrency);
                Assert.AreEqual(prior, File.ReadAllText(path + ".before-reset"));
            });
        }

        [Test]
        public void SuccessfulResetWithOrphanPreviousStartsASeparateProgress()
        {
            WithFile(path =>
            {
                var store = new SaveStore(path);
                new SaveStore(path + ".previous").Save(ValidState(70));
                store.ResetToNewAndSave(10);
                Assert.AreEqual(10, store.LoadOrCreate(0).PazuCurrency);
                Assert.IsFalse(File.Exists(path + ".previous"));
                Assert.IsFalse(File.Exists(path + ".before-reset"));
                Assert.AreEqual(0, Directory.GetFiles(Path.GetDirectoryName(path), "*.reset-*").Length);
            });
        }

        [Test]
        public void ValidClaimAndLedgerSurviveRoundTrip()
        {
            WithFile(path =>
            {
                var store = new SaveStore(path);
                store.Save(ValidState(44));
                var state = store.LoadOrCreate(0);
                Assert.AreEqual(44, state.PazuCurrency);
                Assert.AreEqual(1, state.GetClaimCount("local-test"));
                Assert.AreEqual(-5, state.Ledger[0].PazuCurrencyDelta);
            });
        }
    }
}
