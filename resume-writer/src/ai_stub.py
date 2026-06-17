import os
from ai_provider import modify_text as provider_modify


KEYWORD_SETS = {
    'digital media': ['media planning', 'media buying', 'campaign optimization', 'cross-functional collaboration', 'project management', 'agency coordination'],
    'email': ['email marketing', 'direct mail', 'deliverability', 'ESP', 'segmentation'],
    'analytics': ['GA4', 'funnel analysis', 'attribution', 'ROAS', 'CPL']
}


def score_keywords(job_description):
    kd = (job_description or '').lower()
    found = set()
    for k, kws in KEYWORD_SETS.items():
        if k in kd:
            found.update(kws)
    if not found:
        found.update(['campaign management', 'budget optimization', 'audience targeting'])
    return list(found)


def modify_text(original_text, job_description='', job_title='', company=''):
    # Prefer real AI provider when available
    try:
        modified = provider_modify(original_text, job_description=job_description, job_title=job_title, company=company)
        if modified:
            return modified
    except Exception:
        pass

    # Fallback: simple keyword injection
    keywords = score_keywords((job_description or '') + ' ' + (job_title or '') + ' ' + (company or ''))
    lines = (original_text or '').split('\n')
    out_lines = []
    for idx, line in enumerate(lines):
        out_lines.append(line)
        if line.strip().startswith('-') or line.strip().startswith('•') or line.strip().startswith('*') or (len(line.strip())>0 and line.strip()[0].isupper() and len(line.strip())<120 and ' ' in line.strip() and not line.strip().endswith(')')):
            if keywords:
                kw = keywords[idx % len(keywords)]
                out_lines.append(f"• Optimized for {kw}")
    return '\n'.join(out_lines)
