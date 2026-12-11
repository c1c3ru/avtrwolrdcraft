namespace AvatarWorld.Core.World
{
    /// <summary>
    /// Placar e regras da quadra de basquete (Level_163), descritas no guia de evidencia de gameplay
    /// (assets/exemplo_jogo_original/Como funciona o Avatar World (1).pdf, secao "Exemplo detalhado: a
    /// quadra de basquete"): cada cesta vale 2 pontos; fazer 3 cestas (6 pontos) revela o segredo da
    /// quadra; o modo de reinicio devolve a bola e o placar ao estado inicial sem sair da cena.
    /// </summary>
    public sealed class BasketballCourtState
    {
        public const int PointsPerBasket = 2;
        public const int BasketsToRevealSecret = 3;

        public int Score { get; private set; }
        public int Baskets { get; private set; }
        public bool SecretRevealed { get; private set; }

        /// <summary>Registra uma cesta feita; retorna true quando essa cesta revelou o segredo agora.</summary>
        public bool RegisterBasket()
        {
            Baskets++;
            Score += PointsPerBasket;
            if (SecretRevealed || Baskets < BasketsToRevealSecret) return false;
            SecretRevealed = true;
            return true;
        }

        /// <summary>Modo de reinicio: bola e placar voltam ao comeco, como descrito na evidencia.</summary>
        public void Reset()
        {
            Score = 0;
            Baskets = 0;
            SecretRevealed = false;
        }
    }
}
