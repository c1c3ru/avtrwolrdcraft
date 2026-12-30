using System;
using System.Collections.Generic;
using System.IO;
using System.Text.RegularExpressions;
using AvatarWorld.Core.Avatar;
using AvatarWorld.Core.Economy;
using UnityEngine;

namespace AvatarWorld.Runtime
{
    /// <summary>
    /// Salva e carrega o PlayerState em JSON. Escrita atomica (arquivo temporario + troca) para que uma queda
    /// no meio do save nao corrompa o anterior. A ultima versao substituida fica em .previous para recuperacao.
    /// </summary>
    public sealed class SaveStore
    {
        readonly string _path;
        string PreviousPath => _path + ".previous";

        public SaveStore(string path)
        {
            if (string.IsNullOrEmpty(path)) throw new ArgumentException("caminho vazio", nameof(path));
            _path = path;
        }

        public static string DefaultPath => Path.Combine(Application.persistentDataPath, "player_state.json");

        public PlayerState LoadOrCreate(int startingPazuCurrency)
        {
            if (!File.Exists(_path)) return PlayerState.CreateNew(startingPazuCurrency);
            // Erro de I/O não significa corrupção: propaga, em vez de apresentar um estado novo.
            var state = Decode(File.ReadAllText(_path), out var problem);
            if (state != null) return state;

            string corrupt = _path + ".corrupt";
            File.Copy(_path, corrupt, true);
            if (File.Exists(PreviousPath))
            {
                string json = File.ReadAllText(PreviousPath);
                state = Decode(json, out _);
                if (state != null)
                {
                    // Restaura o JSON anterior sem usar o primário corrompido como novo backup.
                    WriteAtomic(json, null);
                    Debug.LogWarning("Save ilegivel (" + problem + "); estado anterior recuperado. Cópia em " + corrupt);
                    return state;
                }
            }
            Debug.LogWarning("Save ilegivel (" + problem + "); copia em " + corrupt + ". Iniciando estado novo.");
            return PlayerState.CreateNew(startingPazuCurrency);
        }

        static PlayerState Decode(string json, out string problem)
        {
            PlayerState state;
            try
            {
                state = JsonUtility.FromJson<PlayerState>(json);
            }
            catch (ArgumentException e)
            {
                problem = e.GetType().Name;
                return null;
            }
            if (NullCollection.IsMatch(json) || !HasValidEconomy(state))
            {
                problem = "estado invalido";
                return null;
            }

            // Mantém a migração existente, sem jogar fora moedas e progresso por aparência antiga.
            if (state.Appearance == null) state.Appearance = AvatarAppearance.CreateDefault();
            else state.Appearance.SanitizeInPlace();
            state.SanitizeAvatarSlots();
            state.SanitizePets();
            state.SanitizeCarSelection();
            problem = null;
            return state;
        }

        // JsonUtility converte "Claims": null em lista vazia, o que zeraria os limites de resgate.
        // Campo ausente continua valido (save antigo). Aspas dentro de strings vem escapadas e nao casam.
        static readonly Regex NullCollection = new Regex("\"(Claims|Ledger)\"\\s*:\\s*null");

        // A corrupt count can bypass a one-time/limited claim. Do not merge or
        // silently discard records: use whole-state recovery instead.
        static bool HasValidEconomy(PlayerState state)
        {
            if (state == null || state.PazuCurrency < 0 || state.LoyaltyPoints < 0 ||
                state.Claims == null || state.Ledger == null) return false;

            var seen = new HashSet<string>(StringComparer.Ordinal);
            foreach (var claim in state.Claims)
                if (claim == null || string.IsNullOrEmpty(claim.ItemGuid) || claim.Count < 0 ||
                    !seen.Add(claim.ItemGuid)) return false;
            foreach (var transaction in state.Ledger)
                if (transaction == null || string.IsNullOrEmpty(transaction.TransactionId)) return false;
            return true;
        }

        /// <summary>
        /// Apaga o save do jogador (reiniciar progresso). Antes guarda uma copia em "&lt;save&gt;.before-reset" (sobrescreve a anterior),
        /// para o reset nao ser irreversivel por engano. Sem save, nao faz nada.
        /// </summary>
        public void ResetToNew()
        {
            if (!File.Exists(_path)) return;
            File.Copy(_path, _path + ".before-reset", true);
            File.Delete(PreviousPath);
            File.Delete(_path);
        }

        /// <summary>Publica o save novo antes de reiniciar o estado em memória e não recupera progresso anterior após o reset.</summary>
        public void ResetToNewAndSave(int startingPazuCurrency)
        {
            string json = JsonUtility.ToJson(PlayerState.CreateNew(startingPazuCurrency), true);
            string dir = Path.GetDirectoryName(_path);
            if (!string.IsNullOrEmpty(dir)) Directory.CreateDirectory(dir);
            string tmp = _path + ".tmp";
            File.WriteAllText(tmp, json); // Falha aqui não altera nenhum save confirmado.

            string retiredPrevious = null;
            try
            {
                // Retire o backup antigo da recuperação automática, sem apagá-lo até confirmar a troca.
                if (Directory.Exists(PreviousPath)) throw new IOException("backup anterior não é um arquivo");
                if (File.Exists(PreviousPath))
                {
                    string retired = PreviousPath + ".reset-" + Guid.NewGuid().ToString("N");
                    File.Move(PreviousPath, retired);
                    retiredPrevious = retired;
                }

                if (File.Exists(_path)) File.Replace(tmp, _path, _path + ".before-reset");
                else File.Move(tmp, _path);
            }
            catch (Exception resetError)
            {
                if (retiredPrevious != null)
                {
                    try { File.Move(retiredPrevious, PreviousPath); }
                    catch (Exception restoreError) when (restoreError is IOException || restoreError is UnauthorizedAccessException)
                    {
                        throw new IOException("Reset falhou; backup anterior preservado em " + retiredPrevious,
                            new AggregateException(resetError, restoreError));
                    }
                }
                throw;
            }
            finally { DeleteResetArtifact(tmp); }

            // A troca já foi confirmada; erro de limpeza não deve anunciar um reset falso.
            if (retiredPrevious != null) DeleteResetArtifact(retiredPrevious);
        }

        static void DeleteResetArtifact(string path)
        {
            try { File.Delete(path); }
            catch (Exception e) when (e is IOException || e is UnauthorizedAccessException)
            {
                Debug.LogWarning("Reset: não foi possível remover temporário " + path);
            }
        }

        /// <summary>
        /// Volta o estado em memoria a um jogo novo mantendo a mesma instancia (Home, loja, editor e mundo guardam a referencia).
        /// Campos [NonSerialized] nao fazem parte do save e ficam como estao.
        /// </summary>
        public static void ResetInPlace(PlayerState state, int startingPazuCurrency)
        {
            if (state == null) throw new ArgumentNullException(nameof(state));
            JsonUtility.FromJsonOverwrite(JsonUtility.ToJson(PlayerState.CreateNew(startingPazuCurrency)), state);
            if (state.Appearance == null) state.Appearance = AvatarAppearance.CreateDefault();
            state.SanitizeAvatarSlots();
            state.SanitizePets();
            state.SanitizeCarSelection();
        }

        public void Save(PlayerState state)
        {
            if (state == null) throw new ArgumentNullException(nameof(state));
            if (!HasValidEconomy(state)) throw new ArgumentException("estado econômico inválido", nameof(state));
            WriteAtomic(JsonUtility.ToJson(state, true), PreviousPath);
        }

        void WriteAtomic(string json, string backup)
        {
            string dir = Path.GetDirectoryName(_path);
            if (!string.IsNullOrEmpty(dir)) Directory.CreateDirectory(dir);

            string tmp = _path + ".tmp";
            File.WriteAllText(tmp, json);
            if (File.Exists(_path)) File.Replace(tmp, _path, backup);
            else
            {
                // Um save novo não pode recuperar uma versão órfã de outro progresso.
                if (backup != null) File.Delete(backup);
                File.Move(tmp, _path);
            }
        }
    }
}
