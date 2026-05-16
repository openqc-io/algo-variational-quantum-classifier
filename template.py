"""Ported from the in-image builtin registry (was added during
the enrichment phase; this file finishes the migration to a standalone
openqc-io/algo-* repo so the algorithm lives in the catalog like every
other one).

Sandbox: no imports — all logic is pure dict construction on Python
built-ins. See vortex_common.algorithm_executor.validate_template_ast
for the full rule set.
"""


class AlgorithmTemplate:

    def build(self, input_data, ctx):
        backend = ctx.get("backend", "auto") if isinstance(ctx, dict) else "auto"
        return {
            "type": "vqa",
            "backend_id": backend,
            "provider": "vortex",
            "vqa_config": {
                "preset": "vqc",
                "ansatz_type": "custom",
                "preset_data": {
                    "num_features": input_data.get("num_features", 2),
                    "num_layers": input_data.get("num_layers", 2),
                },
                "parameters": [f"theta_{i}" for i in range(input_data.get("num_features", 2) * input_data.get("num_layers", 2) * 3)],
                "initial_params": [0.1] * (input_data.get("num_features", 2) * input_data.get("num_layers", 2) * 3),
                "observable": {"type": "expectation", "qubits": [0]},
                "optimizer": input_data.get("optimizer", "COBYLA"),
                "max_iterations": 200,
                "shots_per_iteration": 2048,
            },
        }

    def interpret(self, raw_result, input_data):
        result = raw_result
        return {
            "accuracy": 1.0 - abs(result.get("optimal_cost", 0.5)),
            "optimal_params": result.get("optimal_params", []),
            "total_iterations": result.get("total_iterations", 0),
        }
