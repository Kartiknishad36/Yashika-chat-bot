"""
Simple AI helpers using free public endpoints.
Replace with your own API keys for better quality.
"""
import aiohttp
import logging

LOGGER = logging.getLogger("ShizuChat.AI")


async def ask_gemini(prompt: str) -> str:
    """
    Uses a simple free Gemini-style proxy.
    For production, set GEMINI_API_KEY in env and call Google API directly.
    """
    try:
        url = "https://text.pollinations.ai/"
        async with aiohttp.ClientSession() as session:
            async with session.post(
                url,
                json={"messages": [{"role": "user", "content": prompt}]},
                timeout=aiohttp.ClientTimeout(total=30),
            ) as resp:
                if resp.status == 200:
                    text = await resp.text()
                    return text.strip() or "No response from AI."
                return f"AI service returned status {resp.status}"
    except Exception as e:
        LOGGER.error(f"AI error: {e}")
        return f"Sorry, AI is currently unavailable. ({type(e).__name__})"


async def ask_blackbox(prompt: str) -> str:
    """Code-focused helper – same backend for simplicity."""
    code_prompt = f"You are a coding assistant. Answer clearly:\n\n{prompt}"
    return await ask_gemini(code_prompt)
