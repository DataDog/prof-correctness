# Node.js Allocation Profiling Test

This test validates Node.js allocation profiling by reusing the same controlled
allocation pattern as `node_heap`, with `DD_PROFILING_ALLOCATION_ENABLED=1`.

The scenario runs on Node.js 26 because Node allocation profiling is only
available there. The `@datadog/pprof` package must therefore provide a native
prebuild for Node ABI 147, which the `dev` tag used by all node scenarios does.

## Test Behavior

The test creates two allocation functions:
- `a(size, refs)`: Allocates strings of 2MB each
- `b(size, refs)`: Allocates strings of 4MB each (2x larger than `a`)

Both functions are called once per iteration in a timed loop, creating equal numbers of allocations but different total allocated bytes.

## Expected Profiling Results

The allocation-mode heap profile includes both live (`inuse_*`) and total
allocated (`alloc_*`) sample types. Only the `alloc_*` types are asserted.

While allocation profiling is on, the heap profiler is restarted on every
upload to bound the memory held by allocation samples. As a result `inuse_*`
only covers objects allocated since the last restart, so its values depend on
upload timing rather than on what is actually live. This is a known limitation
of the current allocation profiler; restore the `inuse_*` assertions (expected
to match `node_heap`) once it is fixed.

**Allocated Objects Profile**: `alloc_objects`
- Expected: `100` for `a` and `100` for `b`, within 5% error margin

**Allocated Space Profile**: `alloc_space`
- Expected: `33%` `a` / `66%` `b`, proportional to allocation sizes, within 5% error margin
