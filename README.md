# TinyRayTracer CPU performance study

[Source and reproduction scripts](https://github.com/wangpeng07-art/tinyraytracer) · [Upstream](https://github.com/ssloy/tinyraytracer/tree/ce6b7852b7de11d485c017e16a9b990b94a66322) (WTFPL per upstream README).

Run `python3 verify.py` here to recompute the table from [raw.csv](raw.csv). See [summary.csv](summary.csv) for all nine configurations. The digest is for this build; a different compiler or math library may round colors differently. The harness compares every output against its own local reference.

## Protocol

Kali Linux 7.2.15+kali-amd64, VMware, Ryzen 9 7945HX, 4 vCPU, 7.7 GiB RAM. GCC 16.2.0, -O3 -std=c++17 -fopenmp -ffp-contract=off. Upstream 1024×768 scene. One reference run followed by ten shuffled rounds (seed 2027), excluding round zero from statistics. Median wall time includes startup and PPM output; verification and compilation are outside timing. Throughput in MPixels/s = 786.432 / milliseconds.

| Source | 1 thread (ms) | 2 threads | 4 threads | vs upstream at 4 threads |
|---|---:|---:|---:|---:|
| ce6b785 upstream |218.846|154.605|111.856|1.000×|
| 7b560ef pruning |94.422|75.024|65.690|1.703×|
| eed1d0f pruning + dynamic rows |90.735|63.185|43.195|2.590×|

The final 5.066× ratio relative to serial upstream includes both algorithm and threading gains. Row scheduling helps distribute expensive reflective regions. Actual worker idle times were not recorded. The scene is fixed; gains can vary with material mix.

## Independent work counts

Running `python count_work.py` in the source repository on Windows (MinGW GCC 13.2.0, single thread, no OpenMP) counted 3,471,604 → 1,295,911 cast_ray calls and 7,499,362 → 2,790,401 scene_intersect calls. The latter includes shadow queries. Both optimized versions have the same counts. These instrumented runs are excluded from all Kali timings.

AI assistance was used for implementation, verification tooling and documentation. Measurements came from real executions.
