# Reconfigurable FPGA DSP Accelerator

## Project Overview

A parameterized, fixed-point digital signal processing accelerator implemented in SystemVerilog, supporting four runtime-selectable FIR filtering modes.

## Filtering Modes

| Selection | Filtering mode |
|---|---|
| 00 | Low-pass |
| 01 | High-pass |
| 10 | Band-pass |
| 11 | Band-stop |

## Project Objectives

- Develop a unified Python-based FIR coefficient-generation pipeline.
- Implement a runtime-configurable FIR accelerator.
- Investigate hardware resource sharing through coefficient multiplexing.
- Optimize arithmetic through coefficient symmetry and pipelining.
- Verify RTL functionality against a bit-exact Python reference model.
- Evaluate numerical accuracy, resource utilization, latency and throughput.

## Baseline Specifications

| Parameter | Value |
|---|---|
| Sampling frequency | 8 kHz |
| Baseline tap count | 33 |
| Input width | Signed 16-bit |
| Coefficient format | Q1.15 |
| Window function | Hamming |
| Minimum stopband attenuation | 40 dB |
| Maximum passband deviation | 1 dB |

## Development Tools

- Python
- NumPy, SciPy, Matplotlib and pytest
- SystemVerilog
- Icarus Verilog
- GTKWave
- Yosys
- VS Code and WSL Ubuntu

## Project Status

In development. Initial mathematical design and architecture planning completed. Software modelling and hardware implementation are pending.