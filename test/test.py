# SPDX-FileCopyrightText: © 2024 Tiny Tapeout
# SPDX-License-Identifier: Apache-2.0

import cocotb
from cocotb.triggers import ClockCycles


@cocotb.test()
async def test_project(dut):
    dut._log.info("Start")

    dut.ena.value = 1
    dut.ui_in.value = 0
    dut.uio_in.value = 0
    dut.rst_n.value = 1

    segments = (
        0x3F,  # 0
        0x06,  # 1
        0x5B,  # 2
        0x4F,  # 3
        0x66,  # 4
        0x6D,  # 5
        0x7D,  # 6
        0x07,  # 7
        0x7F,  # 8
        0x6F,  # 9
    )

    for digit, expected in enumerate(segments):
        dut.ui_in.value = digit
        await ClockCycles(dut.clk, 1)
        actual = dut.uo_out.value.integer & 0x7F
        assert actual == expected, (
            f"Digit {digit}: expected 0x{expected:02X}, got 0x{actual:02X}"
        )

