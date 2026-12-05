"""Local inline icons: no font, script or remote request required."""
import html


def social_icon(network):
    paths = {
        'instagram': '<rect x="3" y="3" width="18" height="18" rx="5" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="12" cy="12" r="4" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="17.5" cy="6.5" r="1.2"/>',
        'youtube': '<path d="M22 8a4 4 0 0 0-3-3c-3-.4-11-.4-14 0a4 4 0 0 0-3 3 27 27 0 0 0 0 8 4 4 0 0 0 3 3c3 .4 11 .4 14 0a4 4 0 0 0 3-3 27 27 0 0 0 0-8Z m-12 0 6 4-6 4Z" fill-rule="evenodd"/>',
        'facebook': '<path d="M14 22v-9h3l.5-4H14V7c0-1 .3-2 2-2h2V1.5C17 1.2 16 1 15 1c-3 0-5 2-5 5v3H7v4h3v9Z"/>',
    }
    return '<svg class="social-icon" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true" focusable="false">'+paths[network]+'</svg>'


def social_link(url, network, label, css=''):
    esc = lambda value: html.escape(str(value), quote=True)
    return f'<a class="social-icon-link {esc(css)}" href="{esc(url)}" aria-label="{esc(label)}" title="{esc(label)}" data-social="{network}">'+social_icon(network)+'</a>'


def language_flag(language):
    # Preserve the locale representations already used by the selector.
    flags = {
        'pt': '<path fill="#009739" d="M0 0h30v20H0z"/><path fill="#ffdf00" d="m15 2 12 8-12 8-12-8Z"/><circle fill="#002776" cx="15" cy="10" r="5"/><path d="M10.5 8.5q5-1 9 3" fill="none" stroke="#fff" stroke-width="1"/>',
        'en': '<path fill="#fff" d="M0 0h30v20H0z"/>'+''.join(f'<path fill="#b22234" d="M0 {i*40/13:g}h30v{20/13:g}H0z"/>' for i in range(7))+'<path fill="#3c3b6e" d="M0 0h13v11H0z"/>'+''.join(f'<circle fill="#fff" cx="{x}" cy="{y}" r=".6"/>' for y in [2,4.3,6.6,9] for x in [2,5,8,11]),
        'es': '<path fill="#aa151b" d="M0 0h30v20H0z"/><path fill="#f1bf00" d="M0 5h30v10H0z"/>',
        'fr': '<path fill="#fff" d="M0 0h30v20H0z"/><path fill="#002395" d="M0 0h10v20H0z"/><path fill="#ed2939" d="M20 0h10v20H20z"/>',
        'de': '<path fill="#000" d="M0 0h30v20H0z"/><path fill="#d00" d="M0 6.667h30v6.667H0z"/><path fill="#ffce00" d="M0 13.333h30V20H0z"/>',
        'it': '<path fill="#fff" d="M0 0h30v20H0z"/><path fill="#009246" d="M0 0h10v20H0z"/><path fill="#ce2b37" d="M20 0h10v20H20z"/>',
    }
    return '<svg class="language-flag" viewBox="0 0 30 20" aria-hidden="true" focusable="false">'+flags[language]+'</svg>'


# Lucide geometry observed on the editorial reference, 2026-12-04.
# License: static/assets/lucide-LICENSE.txt. No runtime dependency.
CONTENT_ICONS = {
    'palette': '<circle cx="13.5" cy="6.5" r=".5" fill="currentColor"/><circle cx="17.5" cy="10.5" r=".5" fill="currentColor"/><circle cx="8.5" cy="7.5" r=".5" fill="currentColor"/><circle cx="6.5" cy="12.5" r=".5" fill="currentColor"/><path d="M12 2C6.5 2 2 6.5 2 12s4.5 10 10 10c.926 0 1.648-.746 1.648-1.688 0-.437-.18-.835-.437-1.125-.29-.289-.438-.652-.438-1.125a1.64 1.64 0 0 1 1.668-1.668h1.996c3.051 0 5.555-2.503 5.555-5.554C21.965 6.012 17.461 2 12 2z"/>',
    'heart': '<path d="M19 14c1.49-1.46 3-3.21 3-5.5A5.5 5.5 0 0 0 16.5 3c-1.76 0-3 .5-4.5 2-1.5-1.5-2.74-2-4.5-2A5.5 5.5 0 0 0 2 8.5c0 2.3 1.5 4.05 3 5.5l7 7Z"/>',
    'microscope': '<path d="M6 18h8"/><path d="M3 22h18"/><path d="M14 22a7 7 0 1 0 0-14h-1"/><path d="M9 14h2"/><path d="M9 12a2 2 0 0 1-2-2V6h6v4a2 2 0 0 1-2 2Z"/><path d="M12 6V3a1 1 0 0 0-1-1H9a1 1 0 0 0-1 1v3"/>',
    'handshake': '<path d="m11 17 2 2a1 1 0 1 0 3-3"/><path d="m14 14 2.5 2.5a1 1 0 1 0 3-3l-3.88-3.88a3 3 0 0 0-4.24 0l-.88.88a1 1 0 1 1-3-3l2.81-2.81a5.79 5.79 0 0 1 7.06-.87l.47.28a2 2 0 0 0 1.42.25L21 4"/><path d="m21 3 1 11h-2"/><path d="M3 3 2 14l6.5 6.5a1 1 0 1 0 3-3"/><path d="M3 4h8"/>',
}

def content_icon(name):
    return ('<svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            'stroke-width="2" stroke-linecap="round" stroke-linejoin="round" '
            'aria-hidden="true" focusable="false">'+CONTENT_ICONS[name]+'</svg>')


# Preserve the production designs selected for Publications and Partnerships.
PRODUCTION_ICONS = {'book': '<svg class="icon icon-production" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M3 4h7l2 2 2-2h7v16h-7l-2 1-2-1H3V4M12 6v15"/></svg>', 'globe': '<svg class="icon icon-production" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M3 12h18M12 3a9 9 0 100 18 9 9 0 000-18M12 3c-6 5-6 13 0 18 6-5 6-13 0-18"/></svg>'}

def production_icon(name):
    return PRODUCTION_ICONS[name]
