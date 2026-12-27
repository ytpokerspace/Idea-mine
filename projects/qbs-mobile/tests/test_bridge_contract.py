import unittest
from bridge_contract import ContractError, validate_request, validate_response

def request(**overrides):
    value = {
        "protocol": "qbs-bridge", "protocol_version": "1.0.0",
        "request_id": "req-001", "session_id": "session-001", "trace_id": "trace-001",
        "origin": "slushos", "operation": "qbs.persona.search", "contract_version": "1.0.0",
        "input": {"query": "security reviewer", "limit": 5},
        "requested_permissions": ["qbs.registry.read"], "approval_ref": None,
    }
    value.update(overrides)
    return value

def response(**overrides):
    value = {
        "request_id": "req-001", "status": "ok", "output": {"matches": []},
        "evidence_refs": [], "artifact_refs": [], "audit_event_id": "audit-001",
    }
    value.update(overrides)
    return value

class BridgeContractTests(unittest.TestCase):
    def test_valid_request(self):
        self.assertEqual(validate_request(request())["operation"], "qbs.persona.search")
    def test_unknown_version_rejected(self):
        with self.assertRaisesRegex(ContractError, "unsupported protocol_version"):
            validate_request(request(protocol_version="9.0"))
    def test_unknown_operation_rejected(self):
        with self.assertRaisesRegex(ContractError, "unknown operation"):
            validate_request(request(operation="qbs.shell.execute"))
    def test_unknown_field_rejected(self):
        with self.assertRaisesRegex(ContractError, "unknown fields"):
            validate_request(request(arbitrary_code="print(1)"))
    def test_missing_permission_rejected(self):
        with self.assertRaisesRegex(ContractError, "missing permission"):
            validate_request(request(requested_permissions=[]))
    def test_gated_operation_requires_approval_reference(self):
        with self.assertRaisesRegex(ContractError, "approval_ref"):
            validate_request(request(operation="qbs.job.create", requested_permissions=["qbs.research.create"]))
    def test_gated_operation_with_reference_validates(self):
        self.assertEqual(validate_request(request(operation="qbs.job.create", requested_permissions=["qbs.research.create"], approval_ref="approval-123"))["operation"], "qbs.job.create")
    def test_bad_nested_input_rejected(self):
        with self.assertRaisesRegex(ContractError, "JSON-compatible"):
            validate_request(request(input={"items": object()}))
    def test_valid_response_matches_request(self):
        self.assertEqual(validate_response(response(), "req-001")["status"], "ok")
    def test_response_id_mismatch_rejected(self):
        with self.assertRaisesRegex(ContractError, "mismatch"):
            validate_response(response(), "req-other")
    def test_response_requires_one_of_output_or_error(self):
        value = response(error={"code": "blocked", "message": "blocked", "retryable": False})
        with self.assertRaisesRegex(ContractError, "exactly one"):
            validate_response(value)
    def test_structured_error_validates(self):
        value = response(status="error")
        value.pop("output")
        value["error"] = {"code": "unavailable", "message": "QBS offline", "retryable": True}
        self.assertEqual(validate_response(value)["status"], "error")

if __name__ == "__main__": unittest.main(verbosity=2)
