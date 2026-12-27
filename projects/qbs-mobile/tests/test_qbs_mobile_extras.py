import io, json, tempfile, unittest
from pathlib import Path
from fdroid_api import compact_results
from mcp_server import handle, serve, MODERN_PROTOCOL

MODERN_META={"io.modelcontextprotocol/protocolVersion":MODERN_PROTOCOL,"io.modelcontextprotocol/clientInfo":{"name":"test-client","version":"1"},"io.modelcontextprotocol/clientCapabilities":{}}

class ExtrasTests(unittest.TestCase):
    def test_fdroid_normalization(self):
        got=compact_results({"apps":[{"packageName":"org.example.app","name":"Example","summary":"Demo","license":"MIT"}]})
        self.assertEqual(got[0]["packageName"],"org.example.app")
        self.assertIn("display metadata only",got[0]["source"])
    def test_fdroid_unknown_shape_is_empty(self):
        self.assertEqual(compact_results({"unexpected":[]}),[])
    def test_mcp_modern_discovery(self):
        msg={"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":MODERN_META}}
        result=handle(msg,Path("/tmp/qbs-test"))
        self.assertEqual(result["result"]["supportedVersions"],[MODERN_PROTOCOL])
        self.assertIn("io.modelcontextprotocol/serverInfo",result["result"]["_meta"])
    def test_mcp_modern_tools_list(self):
        msg={"jsonrpc":"2.0","id":2,"method":"tools/list","params":{"_meta":MODERN_META}}
        result=handle(msg,Path("/tmp/qbs-test"))
        self.assertIn("fdroid_search",[x["name"] for x in result["result"]["tools"]])
    def test_mcp_unsupported_version_rejected(self):
        msg={"jsonrpc":"2.0","id":3,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"1900-01-01"}}}
        result=handle(msg,Path("/tmp/qbs-test"))
        self.assertEqual(result["error"]["code"],-32022)
    def test_mcp_legacy_handshake_and_tools_list(self):
        state={}
        init=handle({"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-11-25"}},Path("/tmp/qbs-test"),state)
        self.assertEqual(init["result"]["protocolVersion"],"2025-11-25")
        listed=handle({"jsonrpc":"2.0","id":2,"method":"tools/list"},Path("/tmp/qbs-test"),state)
        self.assertIn("fdroid_search",[x["name"] for x in listed["result"]["tools"]])
    def test_mcp_unknown_method(self):
        out=handle({"jsonrpc":"2.0","id":3,"method":"no.such.method"},Path("/tmp/qbs-test"),{"legacy":True})
        self.assertEqual(out["error"]["code"],-32601)
    def test_mcp_stdio_modern_round_trip(self):
        req={"jsonrpc":"2.0","id":1,"method":"tools/list","params":{"_meta":MODERN_META}}
        inp=io.StringIO(json.dumps(req)+"\n"); out=io.StringIO()
        with tempfile.TemporaryDirectory() as d: serve(inp,out,Path(d))
        self.assertIn('"tools"',out.getvalue())

if __name__ == "__main__": unittest.main()
