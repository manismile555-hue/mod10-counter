import cocotb
from cocotb.clock import Clock
from cocotb.triggers import RisingEdge, Timer
import os
import random
from pathlib import Path
from cocotb_tools.runner import get_runner

@cocotb.test()
async def mod10_basic_test(dut):
    """Basic functionality test for mod10_counter:
       - reset behavior
       - counting when enabled
       - hold when disabled
       - carry on wrap (9 -> 0)
    """

    # Start DUT clock (10 ns period)
    cocotb.start_soon(Clock(dut.clk, 10, unit="ns").start())

    # Apply reset
    dut.rst_n.value = 0
    dut.en.value = 0
    await Timer(25, unit="ns")

    # Release reset
    dut.rst_n.value = 1
    await RisingEdge(dut.clk)   # allow reset to propagate
    await Timer(1, unit="ns")

    # Check reset state
    assert int(dut.q.value) == 0, f"After reset, q={int(dut.q.value)}, expected 0"
    assert int(dut.carry.value) == 0, f"After reset, carry={int(dut.carry.value)}, expected 0"

    #
    # --- TEST COUNTING WHEN ENABLED ---
    #

    dut.en.value = 1
    observed = []

    for cycle in range(15):
        await RisingEdge(dut.clk)
        observed.append(int(dut.q.value))

        # Carry check: carry should be high ONLY during wrap 9 -> 0
        if observed[-1] == 0 and cycle != 0:
            assert int(dut.carry.value) == 1, f"carry NOT asserted on wrap at cycle {cycle}"
        else:
            assert int(dut.carry.value) == 0, f"unexpected carry high when q={observed[-1]}"

    #
    # Build expected sequence (0→9 then wrap)
    #
    expected = []
    c = 0
    for _ in range(15):
        expected.append(c)
        c = 0 if c == 9 else c + 1

    assert observed == expected, f"Count sequence mismatch:\n observed={observed}\n expected={expected}"

    #
    # --- TEST HOLD WHEN DISABLED ---
    #

    # First wait for a clean clock edge
    await RisingEdge(dut.clk)
    dut.en.value = 0           # disable counter

    # Wait another clock to let DUT latch en=0
    await RisingEdge(dut.clk)
    prev = int(dut.q.value)

    # Now verify for several cycles that q stays constant
    for _ in range(5):
        await RisingEdge(dut.clk)
        assert int(dut.q.value) == prev, "Counter changed while enable was 0"

    #
    # --- TEST CARRY GENERATION AGAIN AFTER RE-ENABLING ---
    #

    dut.en.value = 1
    saw_carry = False

    # Wait up to 20 cycles for a wrap
    for _ in range(20):
        await RisingEdge(dut.clk)
        if int(dut.carry.value) == 1:
            saw_carry = True
            break

    assert saw_carry, "Never saw carry after re-enabling counter"

    print("TEST PASSED")

def test_mod10_counter_hidden_runner():
    sim = os.getenv("SIM", "icarus")

    proj_path = Path(__file__).resolve().parent.parent

    sources = [proj_path / "sources/mod10_counter.v"]

    runner = get_runner(sim)
    runner.build(
        sources=sources,
        hdl_toplevel="mod10_counter",
        always=True,
    )
    runner.test(hdl_toplevel="mod10_counter", test_module="test_mod10_counter_hidden")
