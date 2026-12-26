"""MCP tool definitions wrapping DCMG-Net capabilities.

Notes:
- Pure-Python core functions are decoupled from the FastMCP transport so they
  can be unit-tested in CI without running an MCP server or loading GPU weights.
- When `fastmcp` is installed locally, run this file directly to register all
  three tools via stdio/HTTP transport.
"""

from __future__ import annotations

from typing import Any

LOW_SNR_THRESHOLD = 0.02


def diagnose_modality_snr(mean_rgb_luminance: float) -> dict[str, Any]:
    """Check whether visible-light channel falls below the noise floor (< 0.02)."""
    degraded = mean_rgb_luminance < LOW_SNR_THRESHOLD
    return {
        "mean_rgb_luminance": round(float(mean_rgb_luminance), 4),
        "i_day_switch": 0 if degraded else 1,
        "recommended_branch": "ir_only_safe_mode" if degraded else "dual_branch_fusion",
        "reason": (
            f"Luminance {mean_rgb_luminance:.4f} < {LOW_SNR_THRESHOLD}; optical channel disabled."
            if degraded
            else "Visible-light SNR is sufficient for cross-modal gated fusion."
        ),
    }


def detect_rgb_ir(rgb_path: str, ir_path: str) -> dict[str, Any]:
    """Placeholder contract for DCMG-Net dual-branch detection inference."""
    return {
        "mode": "mock",
        "rgb_path": rgb_path,
        "ir_path": ir_path,
        "detections": [],
        "note": "Attach ONNX/PyTorch weights to replace this mock inference response.",
    }


def explain_fusion_gate(mean_rgb_luminance: float) -> dict[str, Any]:
    """Summarize DECA/DEPA gating bias for Agent natural-language explanation."""
    diag = diagnose_modality_snr(mean_rgb_luminance)
    ir_weight = 0.92 if diag["i_day_switch"] == 0 else 0.50
    rgb_weight = round(1.0 - ir_weight, 2)
    return {
        "rgb_gate_weight": rgb_weight,
        "ir_gate_weight": ir_weight,
        "diagnosis": diag,
    }


def register_fastmcp_server() -> Any:
    """Register tools onto a FastMCP server instance when `fastmcp` is available."""
    from fastmcp import FastMCP

    mcp = FastMCP("dcmg-vision-agent")
    mcp.tool()(diagnose_modality_snr)
    mcp.tool()(detect_rgb_ir)
    mcp.tool()(explain_fusion_gate)
    return mcp


if __name__ == "__main__":
    server = register_fastmcp_server()
    server.run()
