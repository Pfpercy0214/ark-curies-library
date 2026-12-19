# Implementation correction after attempt 002

The second execution reached the p=-1/2 stiffness case and stopped when a Newton proposal landed at the zero lower bracket. The negative power is undefined there. The positive source implies that the sought root is strictly above that boundary.

Correction: require a proposal to be strictly above the lower bracket but allow equality with the upper bracket. This preserves the fix for a root exactly at the upper bracket while excluding the known singular lower endpoint. The test grid, root budget, and acceptance tolerances remain unchanged. The failed log, receipt, and code snapshot are retained.
