using System;
using NUnit.Framework;

namespace Harness
{
    public class NUnitShimTests
    {
        static void ExpectAssertionFailure(Action action)
        {
            bool failed = false;
            try { action(); }
            catch (AssertionException) { failed = true; }
            Assert.IsTrue(failed);
        }

        [Test]
        public void IsFalseWithMessageRejectsTrue()
        {
            Assert.IsFalse(false, "valid");
            ExpectAssertionFailure(() => Assert.IsFalse(true, "invalid"));
        }

        [Test]
        public void IsEmptyRejectsNonemptyAndNull()
        {
            Assert.IsEmpty(Array.Empty<int>());
            ExpectAssertionFailure(() => Assert.IsEmpty(new[] { 1 }));
            ExpectAssertionFailure(() => Assert.IsEmpty(null));
        }

        [Test]
        public void AreNotEqualRejectsEqualValues()
        {
            Assert.AreNotEqual("en", "pt");
            ExpectAssertionFailure(() => Assert.AreNotEqual("pt", "pt"));
            ExpectAssertionFailure(() => Assert.AreNotEqual(null, null));
        }

        [Test]
        public void CollectionEqualityRejectsWrongOrderLengthAndNull()
        {
            CollectionAssert.AreEqual(new[] { 8, 3 }, new[] { 8, 3 });
            ExpectAssertionFailure(() => CollectionAssert.AreEqual(new[] { 8, 3 }, new[] { 3, 8 }));
            ExpectAssertionFailure(() => CollectionAssert.AreEqual(new[] { 8, 3 }, new[] { 8 }));
            ExpectAssertionFailure(() => CollectionAssert.AreEqual(new[] { 8 }, null));
        }
    }
}
