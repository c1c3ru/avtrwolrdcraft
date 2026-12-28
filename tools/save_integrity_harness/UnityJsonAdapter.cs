// Host-only adapter for the SaveStore file logic; not a substitute for JsonUtility.
using System;
using System.Text.Json;

namespace UnityEngine
{
    public static class JsonUtility
    {
        static JsonSerializerOptions Options(bool pretty = false) =>
            new JsonSerializerOptions { IncludeFields = true, WriteIndented = pretty };

        public static T FromJson<T>(string json)
        {
            try { return JsonSerializer.Deserialize<T>(json, Options()); }
            catch (JsonException e) { throw new ArgumentException("Invalid JSON", e); }
        }

        public static string ToJson(object value, bool pretty = false) =>
            JsonSerializer.Serialize(value, value.GetType(), Options(pretty));

        // The focused tests never call reset-overwrite; do not simulate it.
        public static void FromJsonOverwrite(string json, object target) =>
            throw new NotSupportedException("Host adapter does not implement overwrite");
    }

    public static class Debug
    {
        public static void LogWarning(object message) => Console.WriteLine(message);
    }

    public static class Application
    {
        public static string persistentDataPath => throw new NotSupportedException("Use an isolated test file");
    }
}
