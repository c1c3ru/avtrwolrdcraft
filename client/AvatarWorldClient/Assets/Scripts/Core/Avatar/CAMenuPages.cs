using System.Collections.Generic;

namespace AvatarWorld.Core.Avatar
{
    /// <summary>Uma página do menu de interações: variantes (configs) de um único handler.</summary>
    public sealed class CAMenuPage
    {
        public SceneCAInstanceInfo Source;
        public CAHandlerEntry Handler;
        public readonly List<int> ConfigIndices = new List<int>();
    }

    /// <summary>
    /// Paginação do menu de animações contextuais (#219, etapa 2), lida nos bytes de
    /// LevelContextualAnimationMenu.InitPages (0x2133520) e GetMaxAnimationItemsPerPage (0x213543c), 1.227:
    /// cada handler abre páginas próprias (Page(menu, caHandler)); as configs do handler entram em ordem e
    /// uma página nova começa quando a anterior atinge o máximo. O máximo é 7 para alvo ILevelAvatar
    /// (LevelCharacter, LevelToddler, LevelBaby) e 6 para LevelAnimal; alvo morto devolve 0 (com log de erro).
    /// Não reproduz: a ordem dos handlers (o original percorre a lista do alvo do último para o primeiro, e a
    /// lista do cliente vem de outra fonte), categorias, miniaturas e IsSingleCAInMenu.
    /// </summary>
    public static class CAMenuPages
    {
        public const int AvatarItemsPerPage = 7;
        public const int AnimalItemsPerPage = 6;

        /// <summary>Máximo de itens por página para o alvo; 0 para tipo desconhecido (sem palpite).</summary>
        public static int MaxItemsPerPage(int targetSpineType)
        {
            switch (targetSpineType)
            {
                case (int)ContextualAnimationRules.SpineKind.Character:
                case (int)ContextualAnimationRules.SpineKind.Toddler:
                case (int)ContextualAnimationRules.SpineKind.Baby: return AvatarItemsPerPage;
                case (int)ContextualAnimationRules.SpineKind.Cat:
                case (int)ContextualAnimationRules.SpineKind.Dog:
                case (int)ContextualAnimationRules.SpineKind.Horse: return AnimalItemsPerPage;
                default: return 0;
            }
        }

        /// <summary>
        /// Monta as páginas na ordem recebida. Configs nulas ou sem nome ficam de fora (o cliente não as toca);
        /// handler sem config válida não gera página.
        /// </summary>
        public static List<CAMenuPage> Build(IEnumerable<(SceneCAInstanceInfo info, CAHandlerEntry handler)> interactions,
            int maxItemsPerPage)
        {
            var pages = new List<CAMenuPage>();
            if (interactions == null || maxItemsPerPage <= 0) return pages;
            foreach (var (info, handler) in interactions)
            {
                if (handler?.configs == null) continue;
                CAMenuPage page = null;
                for (int i = 0; i < handler.configs.Length; i++)
                {
                    var config = handler.configs[i];
                    if (config == null || string.IsNullOrEmpty(config.name)) continue;
                    if (page == null || page.ConfigIndices.Count == maxItemsPerPage)
                    {
                        page = new CAMenuPage { Source = info, Handler = handler };
                        pages.Add(page);
                    }
                    page.ConfigIndices.Add(i);
                }
            }
            return pages;
        }
    }
}
