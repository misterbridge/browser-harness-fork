"""The 🐴 prefix the harness puts on the tab it drives.

It exists for the user watching the browser, so it lives in document.title —
the one channel the page also writes to. The programs below are derived from
MARKER rather than spelling it again: a marker the JS writes but Python does
not recognise is exactly the leak this module exists to prevent.
"""

MARKER = "\U0001F434 "


def strip_title(title):
    """The page's own title: our prefix removed, anything else left alone."""
    title = title or ""
    return title[len(MARKER):] if title.startswith(MARKER) else title


# Applied to the driven tab, and re-applied whenever the page rewrites its own
# title (SPAs do, after load) — otherwise the marker is present or absent
# depending on which of the page and the harness wrote last.
MARK_JS = (
    "(function(){var M='" + MARKER + "';"
    "if(window.top!==window)return;"
    "if(window.__bhTabMarker)return window.__bhTabMarker.apply();"
    "var apply=function(){if(document.title&&!document.title.startsWith(M))document.title=M+document.title};"
    "var obs=new MutationObserver(apply);"
    "var watch=function(){var h=document.head||document.documentElement;"
    "if(h)obs.observe(h,{subtree:true,childList:true,characterData:true});apply()};"
    "window.__bhTabMarker={apply:watch,remove:function(){"
    "obs.disconnect();document.removeEventListener('DOMContentLoaded',watch);"
    "delete window.__bhTabMarker;"
    "if(document.title.startsWith(M))document.title=document.title.slice(M.length)}};"
    "document.head?watch():document.addEventListener('DOMContentLoaded',watch)})()"
)

UNMARK_JS = (
    "(function(){var M='" + MARKER + "';"
    "if(window.__bhTabMarker)return window.__bhTabMarker.remove();"
    "if(document.title.startsWith(M))document.title=document.title.slice(M.length)})()"
)
