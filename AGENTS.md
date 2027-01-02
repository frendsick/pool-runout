## Numeric values

Give a number a descriptive name when its purpose is unclear at the point of use. Use a local variable for a value specific to one calculation and a constant for a shared limit, dimension, or calibration value. Include units where they help. For fitted values, explain what the fit represents and where it came from.

Keep obvious arithmetic and concrete test inputs inline. Preserve independent reference values in tests so a change to the model cannot also change the expected result.

## Sentinel values

Use `Option<T>` for absence and an enum for distinct states. Handle failures explicitly. Do not use ordinary values as sentinels, even behind named constants. For example, use `.None` for an inactive pointer instead of reserving `-1`. If an external API requires a sentinel, translate it at the boundary.
