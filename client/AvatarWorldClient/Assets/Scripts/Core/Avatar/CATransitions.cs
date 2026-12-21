namespace AvatarWorld.Core.Avatar
{
    /// <summary>O que tocar em um passo de uma animação contextual.</summary>
    public struct CAPlayStep
    {
        /// <summary>Falso quando a config pede keepCurrentAnimation: o original não chama SetAnimation.</summary>
        public bool SetsAnimation;
        public string Animation;
        public bool Loop;
        /// <summary>Falso quando o original registra "Not supported!" e não liga nenhum callback de fim.</summary>
        public bool HasCompletion;
    }

    /// <summary>O que o original faz quando uma animação não repetida termina (OnCompleteNotLooped).</summary>
    public enum CACompletion
    {
        None = 0,
        PlayNormal = 1,
        PlayAlternateIdle = 2,
        PlayLockedAnimation = 3,
        ReturnToIdle = 4
    }

    /// <summary>
    /// Transições das animações contextuais (#219, etapa 3), lidas nos bytes da 1.227:
    /// CATargetExtensionMethods.PlayContextualAnimation (0x23ab944) e o fechamento
    /// &lt;PlayContextualAnimation&gt;g__OnCompleteNotLooped|3 (0x23aff1c). Os métodos virtuais do handler foram
    /// identificados pelo slot da vtable no metadata: ShouldPlayPreAnimation (37) e
    /// ShouldReturnToIdleAnimationAtEndOfAnimation (35); a base devolve verdadeiro nos dois, e só oito classes de
    /// handler sobrescrevem (nenhuma delas é um handler do catálogo exportado).
    /// </summary>
    public static class CATransitions
    {
        public const string NotSupportedMessage = "Not supported!";

        /// <summary>Sem tipo informado: pré-animação quando a config tem preAnimation e o handler aceita; senão normal.</summary>
        public static CAPlayType InitialPlayType(CAConfigEntry config, bool handlerShouldPlayPreAnimation = true)
        {
            return config != null && !string.IsNullOrEmpty(config.preAnimation) && handlerShouldPlayPreAnimation
                ? CAPlayType.PlayingPreAnimation
                : CAPlayType.PlayingNormalAnimation;
        }

        /// <summary>
        /// Nome, repetição e callback de fim de um passo. Pré-animação e idle alternativo usam o texto da config
        /// sem montar o nome (sem prefixo nem pasta); a animação normal usa CreateAnimationName. A normal fica em
        /// loop quando repetitions &lt; 1; com repetitions maior que 1 o original toca uma vez e só registra
        /// "Not supported!". Tipo desconhecido devolve passo vazio (no original: "No case found for playType[N]").
        /// </summary>
        public static CAPlayStep Step(CAHandlerEntry handler, int configIndex, CAPlayType playType)
        {
            var config = handler.configs[configIndex];
            if (config.keepCurrentAnimation) return new CAPlayStep { SetsAnimation = false };
            switch (playType)
            {
                case CAPlayType.PlayingPreAnimation:
                    return new CAPlayStep { SetsAnimation = true, Animation = config.preAnimation, Loop = false, HasCompletion = true };
                case CAPlayType.PlayingAlternateIdle:
                    return new CAPlayStep { SetsAnimation = true, Animation = config.alternateIdleAnimation, Loop = true, HasCompletion = true };
                case CAPlayType.PlayingNormalAnimation:
                    bool loop = config.repetitions < 1;
                    return new CAPlayStep {
                        SetsAnimation = true, Animation = handler.AnimationName(configIndex), Loop = loop,
                        HasCompletion = loop || config.repetitions == 1
                    };
                default:
                    return new CAPlayStep { SetsAnimation = false };
            }
        }

        /// <summary>
        /// Próximo passo quando uma animação não repetida termina. Depois do idle alternativo não há próximo passo;
        /// depois da pré-animação vem a normal; depois da normal, o idle alternativo (se houver e o handler
        /// aceitar), senão a animação travada do handler travado, senão o idle apropriado do alvo.
        /// </summary>
        public static CACompletion AfterNotLooped(CAPlayType finished, CAConfigEntry config,
            bool hasLockedHandler = false, bool handlerShouldReturnToIdle = true)
        {
            if (finished == CAPlayType.PlayingAlternateIdle) return CACompletion.None;
            if (finished == CAPlayType.PlayingPreAnimation) return CACompletion.PlayNormal;
            bool hasAlternate = config != null && !string.IsNullOrEmpty(config.alternateIdleAnimation);
            if (hasAlternate && handlerShouldReturnToIdle) return CACompletion.PlayAlternateIdle;
            if (hasLockedHandler) return CACompletion.PlayLockedAnimation;
            if (!handlerShouldReturnToIdle) return CACompletion.None;
            return CACompletion.ReturnToIdle;
        }
    }
}
