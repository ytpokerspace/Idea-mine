import io, json, tempfile, unittest
from pathlib import Path
from bridge_contract import PROTOCOL, PROTOCOL_VERSION
from bridge_runtime import Runtime, serve

def req(rid="r1", op="qbs.persona.search", approval=None):
    perm={"qbs.persona.search":"qbs.registry.read","qbs.job.create":"qbs.research.create"}[op]
    return {"protocol":PROTOCOL,"protocol_version":PROTOCOL_VERSION,"request_id":rid,
        "session_id":"s1","trace_id":"t1","origin":"slushos","operation":op,
        "contract_version":PROTOCOL_VERSION,"input":{"query":"test"},
        "requested_permissions":[perm],"approval_ref":approval}

class RuntimeTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup)
        self.audit=Path(self.tmp.name)/"audit.jsonl"; self.stop=Path(self.tmp.name)/"STOP"
        self.rt=Runtime(self.audit,approval_check=lambda ref,r: ref=="approved-by-host",stop_path=self.stop)
    def events(self): return [json.loads(x) for x in self.audit.read_text().splitlines()]
    def test_dispatch_and_audit(self):
        self.rt.register("qbs.persona.search",lambda d:{"matches":2})
        r=self.rt.handle(req()); self.assertEqual(r["status"],"ok"); self.assertEqual(r["output"]["matches"],2)
        self.assertEqual(self.events()[-1]["decision"],"executed")
    def test_host_checks_approval_reference(self):
        self.rt.register("qbs.job.create",lambda d:{"created":True})
        self.assertEqual(self.rt.handle(req(op="qbs.job.create",approval="forged"))["status"],"blocked")
    def test_valid_approval(self):
        self.rt.register("qbs.job.create",lambda d:{"created":True})
        self.assertEqual(self.rt.handle(req(op="qbs.job.create",approval="approved-by-host"))["status"],"ok")
    def test_approval_callback_exception_fails_closed(self):
        rt=Runtime(self.audit,approval_check=lambda ref,r: (_ for _ in ()).throw(RuntimeError("secret")))
        rt.register("qbs.job.create",lambda d:{"created":True})
        result=rt.handle(req(op="qbs.job.create",approval="anything"))
        self.assertEqual(result["status"],"blocked")
    def test_stop_flag(self):
        self.rt.register("qbs.persona.search",lambda d:{})
        self.stop.touch(); self.assertEqual(self.rt.handle(req())["error"]["code"],"stopped")
    def test_replay_rejected(self):
        self.rt.register("qbs.persona.search",lambda d:{})
        self.rt.handle(req()); self.assertEqual(self.rt.handle(req())["error"]["code"],"replay_detected")
    def test_missing_handler_rejected(self):
        self.assertEqual(self.rt.handle(req())["error"]["code"],"not_implemented")
    def test_unknown_operation_not_registerable(self):
        with self.assertRaises(ValueError): self.rt.register("shell.execute",lambda d:{})
    def test_invalid_json_line(self):
        out=io.StringIO(); serve(self.rt,io.StringIO("{bad}\n"),out)
        self.assertEqual(json.loads(out.getvalue())["error"]["code"],"invalid_json")
    def test_ndjson_round_trip(self):
        self.rt.register("qbs.persona.search",lambda d:{"count":1})
        out=io.StringIO(); serve(self.rt,io.StringIO(json.dumps(req())+"\n"),out)
        self.assertEqual(json.loads(out.getvalue())["output"]["count"],1)
    def test_oversize_line_is_audited_and_rejected(self):
        out=io.StringIO(); serve(self.rt,io.StringIO("x"*70000+chr(10)),out)
        self.assertEqual(json.loads(out.getvalue())["error"]["code"],"message_too_large")
        self.assertEqual(self.events()[-1]["reason"],"message_too_large")
    def test_secret_not_written_to_audit(self):
        self.rt.register("qbs.job.create",lambda d:{"created":True})
        self.rt.handle(req(op="qbs.job.create",approval="approved-by-host"))
        self.assertNotIn("approved-by-host",self.audit.read_text())
    def test_handler_exception_is_sanitized(self):
        self.rt.register("qbs.persona.search",lambda d:1/0)
        r=self.rt.handle(req()); self.assertEqual(r["status"],"error")
        self.assertEqual(r["error"]["message"],"handler failed; details withheld")

if __name__=="__main__": unittest.main()
