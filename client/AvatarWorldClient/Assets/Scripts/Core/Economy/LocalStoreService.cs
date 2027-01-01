using System;

namespace AvatarWorld.Core.Economy
{
    /// <summary>
    /// Servidor de loja local (offline). Compra apenas com moedas do jogo; recusa itens de dinheiro real.
    /// Uma compra recusada nao altera saldo, contagem de resgates nem o historico.
    /// </summary>
    public sealed class LocalStoreService
    {
        readonly PlayerState _state;
        readonly Func<string> _newTransactionId;

        public LocalStoreService(PlayerState state, Func<string> newTransactionId = null)
        {
            _state = state ?? throw new ArgumentNullException(nameof(state));
            _newTransactionId = newTransactionId ?? (() => Guid.NewGuid().ToString("N"));
        }

        public PlayerState State => _state;

        public ClaimResult Claim(StoreItem item)
        {
            if (item == null || string.IsNullOrEmpty(item.ItemGuid))
                return Fail(ClaimError.UnknownItem, item);

            if (item.RequiresRealMoney)
                return Fail(ClaimError.RequiresRealMoney, item);

            int price = item.IsFree ? 0 : item.PazuCurrencyPrice;
            if (price < 0 || item.LoyaltyPointsReward < 0)
                return Fail(ClaimError.NotAvailable, item);

            int claims = _state.GetClaimCount(item.ItemGuid);
            bool oneTimeDone = item.IsOneTimeClaim && claims >= 1;
            bool limitDone = item.MaxClaims > 0 && claims >= item.MaxClaims;
            if (oneTimeDone || limitDone)
                return Fail(ClaimError.AlreadyClaimed, item, hasReachedMaxClaims: true);

            if (_state.PazuCurrency < price)
                return Fail(ClaimError.InsufficientFunds, item);

            // Não permita que saldo ou contagem válidos sejam convertidos em negativos.
            if ((long)_state.LoyaltyPoints + item.LoyaltyPointsReward > int.MaxValue || claims == int.MaxValue)
                return Fail(ClaimError.NotAvailable, item);

            // Obter a identidade antes de modificar o estado evita débito sem registro
            // se a geração do ID falhar.
            string tx = NewValidTransactionId();
            _state.PazuCurrency -= price;
            _state.LoyaltyPoints += item.LoyaltyPointsReward;
            _state.IncrementClaim(item.ItemGuid);
            _state.Ledger.Add(new TransactionRecord
            {
                TransactionId = tx,
                ItemGuid = item.ItemGuid,
                PazuCurrencyDelta = -price,
                LoyaltyPointsDelta = item.LoyaltyPointsReward,
                Reason = "claim",
            });

            int after = claims + 1;
            bool reached = (item.IsOneTimeClaim && after >= 1) || (item.MaxClaims > 0 && after >= item.MaxClaims);
            return new ClaimResult
            {
                Success = true,
                Error = ClaimError.None,
                TransactionId = tx,
                ItemGuid = item.ItemGuid,
                PazuCurrencyBalance = _state.PazuCurrency,
                LoyaltyPointsBalance = _state.LoyaltyPoints,
                HasReachedMaxClaims = reached,
            };
        }

        /// <summary>Moedas ganhas jogando (mecanicas do nivel). Nao existe caminho de compra de moeda aqui.</summary>
        public void Earn(int pazuCurrency, string reason)
        {
            if (pazuCurrency <= 0) throw new ArgumentOutOfRangeException(nameof(pazuCurrency));
            int balance = checked(_state.PazuCurrency + pazuCurrency);
            string tx = NewValidTransactionId();
            _state.PazuCurrency = balance;
            _state.Ledger.Add(new TransactionRecord
            {
                TransactionId = tx,
                PazuCurrencyDelta = pazuCurrency,
                Reason = reason ?? "earn",
            });
        }

        // O save precisa de um histórico disponível e de uma identidade válida.
        // Recuse antes de qualquer alteração de saldo, pontos ou resgates.
        string NewValidTransactionId()
        {
            if (_state.Ledger == null)
                throw new InvalidOperationException("transaction ledger unavailable");

            string id = _newTransactionId();
            if (string.IsNullOrWhiteSpace(id))
                throw new InvalidOperationException("transaction ID unavailable");

            foreach (var record in _state.Ledger)
                if (record != null && string.Equals(record.TransactionId, id, StringComparison.Ordinal))
                    throw new InvalidOperationException("duplicate transaction ID");

            return id;
        }

        ClaimResult Fail(ClaimError error, StoreItem item, bool hasReachedMaxClaims = false) => new ClaimResult
        {
            Success = false,
            Error = error,
            ItemGuid = item?.ItemGuid,
            PazuCurrencyBalance = _state.PazuCurrency,
            LoyaltyPointsBalance = _state.LoyaltyPoints,
            HasReachedMaxClaims = hasReachedMaxClaims,
        };
    }
}
