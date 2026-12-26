# RadioLAM: where do the 50 measurements go?

[Family](spectrumnet.md) · [Tabulated comparisons](../benchmark_result_card_ledger.md) · [Implementation](json/RLAM-C.json) · [Evaluation record](json/RLAM-E.json)

Use the work key Liu2026RadioLAM and Table V, p. 4410. Compare the four settings inside one terrain and target height. The reported budget is 50 samples per three-layer volume at 3.5 GHz, distinct from 50 per target plane in Zhang2024SpectrumNet.

In dense urban scenes at 30 m the MSEs are 0.0374 without either operation, 0.0291 with projection, 0.0366 with selection and 0.0193 with both. Subtracting the selection-on result from the matching selection-off result gives 0.0008 without projection and 0.0098 with projection. The figure scales the differences by 1000. The arithmetic verifies the presentation, not a model rerun.

## Follow the public code path

At revision 71fe5db, read muti_test.py, data_process/dataset.py and model/phy_model.py in the indexed project.

1. The loader groups paths using their order in index.txt. Record that order and the geographic category.
2. The mixed branch draws a point cloud and a separate three-layer sparse array. The array samples 50 eligible cells across the volume without replacement.
3. The fast propagation branch used in the test script bypasses point-cloud interpolation. Do not add both draws when describing this branch.
4. Candidate selection follows a sparse consistency term. The final MSE is computed over the returned arrays. Record the support for each calculation.

This describes the inspected code. The original masks, weights and runtime configuration remain necessary for a replay.
