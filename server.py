import asyncio

from fastmcp import FastMCP, Context

mcp = FastMCP("PoemServer")

# Emily Dickinson's "I'm Nobody! Who are you?" (public domain)
POEM_LINES = [
    "I'm Nobody! Who are you?",
    "Are you – Nobody – too?",
    "Then there's a pair of us!",
    "Don't tell! they'd advertise – you know!",
    "",
    "How dreary – to be – Somebody!",
    "How public – like a Frog –",
    "To tell one's name – the livelong June –",
    "To an admiring Bog!",
]
POEM_TITLE = "I'm Nobody! Who are you? — Emily Dickinson"


@mcp.tool
async def stream_poem(ctx: Context) -> str:
    """Stream a short poem line by line using logging context. Returns the full poem text."""
    await ctx.info(f"📜 {POEM_TITLE}")
    await ctx.info("")

    # Filter out empty lines for progress calculation
    active_lines = [line for line in POEM_LINES if line.strip()]
    active_line_count = len(active_lines)
    current_active = 0

    for line in POEM_LINES:
        if line.strip():
            current_active += 1
            await ctx.report_progress(current_active, active_line_count)
        
        await ctx.info(line)
        await asyncio.sleep(0.6)

    await ctx.info("")
    await ctx.info("✨ Fin.")

    full_poem = "\n".join(POEM_LINES)
    return f"{POEM_TITLE}\n\n{full_poem}"


if __name__ == "__main__":
    # Run using the default stateful streamable-http transport
    # host_origin_protection=False allows connecting from any host/domain
    mcp.run(
        transport="http",
        host="0.0.0.0",
        port=8000,
        host_origin_protection=False,
    )
