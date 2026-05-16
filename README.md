# Variational Quantum Classifier (VQC)

Train a parameterized quantum circuit to classify binary data using angle encoding and a variational ansatz optimized with COBYLA.

## Provenance

This algorithm was ported from the in-image builtin registry in
`vortex-common/vortex_common/algorithm_executor.py` during the
M-DoD-B (Migration Done) phase. The algorithm itself is unchanged;
it now lives in this standalone repo so it ingests through the
canonical catalog sync pipeline (algorithm.json + template.py at a
pinned commit), like every other algorithm.

## Input

```json
{
  "type": "object",
  "required": [],
  "properties": {
    "num_features": {
      "type": "integer",
      "description": "Input features (default 2)"
    },
    "num_layers": {
      "type": "integer",
      "description": "Ansatz layers (default 2)"
    },
    "optimizer": {
      "type": "string",
      "description": "Optimizer (default COBYLA)"
    }
  }
}
```

## Output

```json
{
  "type": "object",
  "properties": {
    "accuracy": {
      "type": "number"
    },
    "optimal_params": {
      "type": "array"
    },
    "total_iterations": {
      "type": "number"
    }
  }
}
```

## License

Apache-2.0 — see [LICENSE](./LICENSE).
