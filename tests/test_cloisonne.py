import pytest
import graphics.cloisonne as mod

CASES = [
    ("cln_wire_width", (1,)),
    ("cln_glaze_sss", (1,)),
    ("cln_shrink_field", (1,)),
    ("cln_uv_merge", (1,)),
    ("cln_topo_generation", (1,)),
    ("cln_spec_view", (1,)),
    ("load_cloisonne", (1,)),
    ("build_cloisonne", (1,)),
    ("render_cloisonne", (1,)),
    ("validate_cloisonne", (1,)),
    ("metrics_cloisonne", (1,)),
    ("audit_cloisonne", (1,)),
    ("fallback_cloisonne", (1,)),
    ("determinism_cloisonne", (1,)),
    ("replay_cloisonne", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
