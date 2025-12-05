import os
import random
from pathlib import Path

import cocotb
from cocotb import start_soon
from cocotb.clock import Clock
from cocotb.triggers import FallingEdge, NextTimeStep, ReadOnly, RisingEdge, Timer
from cocotb_tools.runner import get_runner

@cocotb.test()
async def example_test(dut):
    pass

def test_mod10_counter_runner():
    sim = os.getenv("SIM", "icarus")

    proj_path = Path(__file__).resolve().parent.parent

    sources = [proj_path / "sources/mod10_counter.v"]

    runner = get_runner(sim)
    runner.build(
        sources=sources,
        hdl_toplevel="mod10_counter",
        always=True,
    )

    runner.test(hdl_toplevel="mod10_counter", test_module="test_mod10_counter")