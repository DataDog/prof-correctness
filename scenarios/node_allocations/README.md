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
allocated (`alloc_*`) sample types.

**In-use Objects Profile**: `inuse_objects`
- Expected: `50` for `a` and `50` for `b`, within 20% error margin, as in `node_heap`: the test clears every other pair of references before it ends, so about half of the allocated strings stay live

**Allocated Objects Profile**: `alloc_objects`
- Expected: `100` for `a` and `100` for `b`, within 5% error margin

**In-use Space Profile**: `inuse_space`
- Expected: `104858800` bytes for `a` (50 × 2MB) within 10% error margin, and `209716400` bytes for `b` (50 × 4MB) within 3% error margin. `a`'s margin is wider than in `node_heap` because its sampled size runs a few percent under the nominal value

**Allocated Space Profile**: `alloc_space`
- Expected: `33%` `a` / `66%` `b`, proportional to allocation sizes, within 5% error margin
