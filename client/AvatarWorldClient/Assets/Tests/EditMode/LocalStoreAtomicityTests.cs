using System;
using AvatarWorld.Core.Economy;
using NUnit.Framework;

namespace AvatarWorld.Core.Tests
{
    public class LocalStoreAtomicityTests
    {
        static StoreItem Item(int reward = 3) => new StoreItem
        {
            ItemGuid = "offline-test-item",
            PazuCurrencyPrice = 10,
            LoyaltyPointsReward = reward,
        };

        static string FailId() => throw new InvalidOperationException("transaction ID unavailable");

        static void ExpectFailure<T>(Action action) where T : Exception
        {
            bool threw = false;
            try { action(); }
            catch (T) { threw = true; }
            Assert.IsTrue(threw);
        }

        [Test]
        public void Claim_IdGenerationFailure_PreservesWholeState()
        {
            var state = PlayerState.CreateNew(100);
            var svc = new LocalStoreService(state, FailId);
            ExpectFailure<InvalidOperationException>(() => svc.Claim(Item()));
            Assert.AreEqual(100, state.PazuCurrency);
            Assert.AreEqual(0, state.LoyaltyPoints);
            Assert.AreEqual(0, state.GetClaimCount(Item().ItemGuid));
            Assert.AreEqual(0, state.Ledger.Count);
        }

        [Test]
        public void Earn_IdGenerationFailure_PreservesWholeState()
        {
            var state = PlayerState.CreateNew(100);
            var svc = new LocalStoreService(state, FailId);
            ExpectFailure<InvalidOperationException>(() => svc.Earn(10, "test"));
            Assert.AreEqual(100, state.PazuCurrency);
            Assert.AreEqual(0, state.Ledger.Count);
        }

        [Test]
        public void Claim_BlankId_PreservesWholeState()
        {
            foreach (string id in new[] { null, "", "  " })
            {
                var state = PlayerState.CreateNew(100);
                var svc = new LocalStoreService(state, () => id);
                ExpectFailure<InvalidOperationException>(() => svc.Claim(Item()));
                Assert.AreEqual(100, state.PazuCurrency);
                Assert.AreEqual(0, state.LoyaltyPoints);
                Assert.AreEqual(0, state.GetClaimCount(Item().ItemGuid));
                Assert.AreEqual(0, state.Ledger.Count);
            }
        }

        [Test]
        public void Earn_BlankId_PreservesWholeState()
        {
            foreach (string id in new[] { null, "", "  " })
            {
                var state = PlayerState.CreateNew(100);
                var svc = new LocalStoreService(state, () => id);
                ExpectFailure<InvalidOperationException>(() => svc.Earn(10, "test"));
                Assert.AreEqual(100, state.PazuCurrency);
                Assert.AreEqual(0, state.Ledger.Count);
            }
        }

        [Test]
        public void Claim_DuplicateId_PreservesPriorTransactionAndBalances()
        {
            var state = PlayerState.CreateNew(100);
            var svc = new LocalStoreService(state, () => "same-id");
            svc.Earn(10, "first");
            var prior = state.Ledger[0];
            ExpectFailure<InvalidOperationException>(() => svc.Claim(Item()));
            Assert.AreEqual(110, state.PazuCurrency);
            Assert.AreEqual(0, state.LoyaltyPoints);
            Assert.AreEqual(0, state.GetClaimCount(Item().ItemGuid));
            Assert.AreEqual(1, state.Ledger.Count);
            Assert.AreEqual(prior, state.Ledger[0]);
            Assert.AreEqual(10, prior.PazuCurrencyDelta);
        }

        [Test]
        public void Earn_DuplicateId_PreservesPriorClaim()
        {
            var state = PlayerState.CreateNew(100);
            var svc = new LocalStoreService(state, () => "same-id");
            Assert.IsTrue(svc.Claim(Item()).Success);
            var prior = state.Ledger[0];
            ExpectFailure<InvalidOperationException>(() => svc.Earn(10, "test"));
            Assert.AreEqual(90, state.PazuCurrency);
            Assert.AreEqual(3, state.LoyaltyPoints);
            Assert.AreEqual(1, state.GetClaimCount(Item().ItemGuid));
            Assert.AreEqual(1, state.Ledger.Count);
            Assert.AreEqual(prior, state.Ledger[0]);
            Assert.AreEqual(-10, prior.PazuCurrencyDelta);
        }

        [Test]
        public void Claim_MissingLedger_PreservesBalancesAndClaims()
        {
            var state = PlayerState.CreateNew(100);
            state.Ledger = null;
            var svc = new LocalStoreService(state, () => "new-id");
            ExpectFailure<InvalidOperationException>(() => svc.Claim(Item()));
            Assert.AreEqual(100, state.PazuCurrency);
            Assert.AreEqual(0, state.LoyaltyPoints);
            Assert.AreEqual(0, state.GetClaimCount(Item().ItemGuid));
            Assert.IsTrue(state.Ledger == null);
        }

        [Test]
        public void Earn_MissingLedger_PreservesBalance()
        {
            var state = PlayerState.CreateNew(100);
            state.Ledger = null;
            var svc = new LocalStoreService(state, () => "new-id");
            ExpectFailure<InvalidOperationException>(() => svc.Earn(10, "test"));
            Assert.AreEqual(100, state.PazuCurrency);
            Assert.IsTrue(state.Ledger == null);
        }

        [Test]
        public void Claim_LoyaltyOverflow_IsRefusedWithoutDebitOrRecord()
        {
            var state = PlayerState.CreateNew(100);
            state.LoyaltyPoints = int.MaxValue;
            var result = new LocalStoreService(state).Claim(Item());
            Assert.IsFalse(result.Success);
            Assert.AreEqual(ClaimError.NotAvailable, result.Error);
            Assert.AreEqual(100, state.PazuCurrency);
            Assert.AreEqual(int.MaxValue, state.LoyaltyPoints);
            Assert.AreEqual(0, state.GetClaimCount(Item().ItemGuid));
            Assert.AreEqual(0, state.Ledger.Count);
        }

        [Test]
        public void Claim_UnlimitedCountAtMaximum_IsRefusedWithoutDebitOrRecord()
        {
            var state = PlayerState.CreateNew(100);
            state.Claims.Add(new ClaimCount { ItemGuid = Item().ItemGuid, Count = int.MaxValue });
            var result = new LocalStoreService(state).Claim(Item());
            Assert.IsFalse(result.Success);
            Assert.AreEqual(ClaimError.NotAvailable, result.Error);
            Assert.AreEqual(100, state.PazuCurrency);
            Assert.AreEqual(0, state.LoyaltyPoints);
            Assert.AreEqual(int.MaxValue, state.GetClaimCount(Item().ItemGuid));
            Assert.AreEqual(0, state.Ledger.Count);
        }

        [Test]
        public void Earn_BalanceOverflow_ThrowsWithoutChangingBalanceOrLedger()
        {
            var state = PlayerState.CreateNew(int.MaxValue);
            var svc = new LocalStoreService(state);
            ExpectFailure<OverflowException>(() => svc.Earn(1, "test"));
            Assert.AreEqual(int.MaxValue, state.PazuCurrency);
            Assert.AreEqual(0, state.Ledger.Count);
        }

        [Test]
        public void ClaimAndEarn_ExactMaximumRemainValidAndRecorded()
        {
            var state = PlayerState.CreateNew(int.MaxValue - 5);
            state.LoyaltyPoints = int.MaxValue - 3;
            state.Claims.Add(new ClaimCount { ItemGuid = Item().ItemGuid, Count = int.MaxValue - 1 });
            int next = 0;
            var svc = new LocalStoreService(state, () => "tx" + (++next));
            var result = svc.Claim(Item());
            Assert.IsTrue(result.Success);
            Assert.AreEqual(int.MaxValue, state.LoyaltyPoints);
            Assert.AreEqual(int.MaxValue, state.GetClaimCount(Item().ItemGuid));
            svc.Earn(15, "test");
            Assert.AreEqual(int.MaxValue, state.PazuCurrency);
            Assert.AreEqual(2, state.Ledger.Count);
            Assert.AreEqual("tx1", state.Ledger[0].TransactionId);
            Assert.AreEqual(-10, state.Ledger[0].PazuCurrencyDelta);
            Assert.AreEqual(3, state.Ledger[0].LoyaltyPointsDelta);
            Assert.AreEqual("tx2", state.Ledger[1].TransactionId);
            Assert.AreEqual(15, state.Ledger[1].PazuCurrencyDelta);
        }
    }
}
