using System.Linq;
using AvatarWorld.Core.Avatar;
using AvatarWorld.Core.Economy;
using NUnit.Framework;

namespace AvatarWorld.Core.Tests
{
    /// <summary>
    /// Cobre a conexao entre os IDs de roupa com gate de expansao confirmado (T033,
    /// out/recon/tasks/T033/clothing-gates-crosswalk.json: 64 IDs, correspondencia exata de nome contra
    /// ExpansionPacksBuildData) e o sistema de economia ja existente (PackGate/StoreCatalog/StorePackContent),
    /// aplicada por tools/clothing_pack_gate_build.py. Nao roda no Unity nesta sessao (ver memoria
    /// feedback_defer_tests_backlog); so escrito e validado pela leitura dos dados, para o lote adiado.
    /// </summary>
    public class ClothingPackGateTests
    {
        // Os 14 dos 64 IDs confirmados cujo pacote original ja tem combo real (carta/arte/preco) na loja local.
        static readonly (string Offer, string Item)[] ConfirmedWithRealOffer =
        {
            ("bundle-PB21", "legs_shoes_110"), ("bundle-PB21", "legs_shoes_111"), ("bundle-PB21", "legs_shoes_112"),
            ("bundle-PB21", "legs_shoes_113"), ("bundle-PB21", "legs_shoes_114"), ("bundle-PB21", "legs_shoes_115"),
            ("bundle-PB21", "legs_shoes_116"), ("bundle-PB21", "legs_shoes_117"), ("bundle-PB21", "legs_shoes_118"),
            ("bundle-PB16", "legs_shoes_107"), ("bundle-PB16", "legs_shoes_108"), ("bundle-PB16", "legs_shoes_109"),
            ("bundle-PB24", "legs_shoes_119"),
            ("bundle-PB13", "legs_shoes_127"),
        };

        // Amostra dos 50 dos 64 IDs confirmados cujo pacote original (ex.: PumpkinPartyReworkP161, Dog_P,
        // DreamyBabyPF33) nao tem combo nem arte na loja local ainda (out/recon/tasks/T033/clothing-gates-pending-offers.json).
        // Ficam livres de proposito nesta PR: gate-los sem preco/carta real seria inventar evidencia (CLAUDE.md).
        static readonly string[] ConfirmedButPendingOffer =
        {
            "legs_shoes_604", "shirt_special_198", "bottom_special_154", // PumpkinPartyReworkP161
            "accessories_body_neck_32", "accessories_face_glasses_13", // Dog_P
        };

        [Test]
        public void ConfirmedItemsWithRealOffer_AreListedUnderTheirBundleInStorePackContent()
        {
            foreach (var (offer, item) in ConfirmedWithRealOffer)
                CollectionAssert.Contains(StorePackContent.ItemsByOffer[offer], item,
                    $"{item} deveria estar em {offer} (T033)");
        }

        [Test]
        public void ConfirmedItemsWithRealOffer_AreLockedUntilTheMatchingBundleIsBought()
        {
            var state = PlayerState.CreateNew(10000);
            foreach (var (offer, item) in ConfirmedWithRealOffer)
                Assert.IsTrue(PackGate.IsLocked(state, item), $"{item} deveria estar bloqueada antes da compra de {offer}");

            foreach (var offer in new[] { "bundle-PB21", "bundle-PB16", "bundle-PB24", "bundle-PB13" })
                Assert.IsTrue(StoreCatalog.Buy(state, StoreCatalog.Find(offer)).Success, offer);

            foreach (var (_, item) in ConfirmedWithRealOffer)
                Assert.IsFalse(PackGate.IsLocked(state, item), $"{item} deveria estar liberada depois da compra");
        }

        [Test]
        public void ConfirmedItemsWithoutARealOffer_StayFree_NoPriceOrCardWasInvented()
        {
            var state = PlayerState.CreateNew(0);
            foreach (var item in ConfirmedButPendingOffer)
                Assert.IsFalse(PackGate.IsLocked(state, item),
                    $"{item} tem flag de expansao confirmada (T033) mas sem combo/arte na loja local; " +
                    "nao deve ser bloqueada sem preco real (ver out/recon/tasks/T033/clothing-gates-pending-offers.json)");
        }

        [Test]
        public void ConfirmedItemsWithRealOffer_AreAllPresentInTheEditorCatalog()
        {
            // Mesma garantia que PackGateTests.PackItems_AreInTheEditorCatalogAndOffersExist ja cobre de forma
            // generica para StorePackContent; aqui, so para os IDs novos do T033, deixa a evidencia explicita.
            foreach (var (_, item) in ConfirmedWithRealOffer)
                Assert.IsTrue(AvatarCatalog.OptionsByCategory[AvatarCatalog.CategoryShoes].Contains(item),
                    $"{item} deveria existir em AvatarCatalogData (categoria Shoes)");
        }
    }
}
