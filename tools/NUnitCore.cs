// Standalone NUnit entry point for the engine-independent Core assembly.
using System;
using System.Collections.Generic;
using System.IO;
using System.Reflection;
using NUnit.Framework.Api;
using NUnit.Framework.Interfaces;
using NUnit.Framework.Internal;

internal sealed class NUnitCore : ITestListener
{
    public void TestStarted(ITest test) {}
    public void TestOutput(TestOutput output) {}

    public void TestFinished(ITestResult result)
    {
        if (result.ResultState.Status != TestStatus.Passed && !result.Test.IsSuite)
            Console.Error.WriteLine($"{result.FullName} {result.ResultState} {result.Message}");
    }

    public static int Main(string[] args)
    {
        var runner = new NUnitTestAssemblyRunner(new DefaultTestAssemblyBuilder());
        var suite = runner.Load(Assembly.GetExecutingAssembly(), new Dictionary<string, object>());
        var result = runner.Run(new NUnitCore(), TestFilter.Empty);
        using (var output = new StreamWriter(File.Open(args[0], FileMode.CreateNew)))
            output.Write(result.ToXml(true).OuterXml);
        Console.WriteLine($"NUnit Core  {result.PassCount}/{suite.TestCaseCount} passed");
        return result.ResultState.Status == TestStatus.Passed
            && result.PassCount > 0 && result.PassCount == suite.TestCaseCount ? 0 : 1;
    }
}
