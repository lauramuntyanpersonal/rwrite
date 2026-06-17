import os

# This is a placeholder. If you have an OpenAI API key, you can implement a call here.
# The function should take the original text and a job description and return a modified text
# that preserves length and adds relevant keywords. For now we'll do a simple keyword injection.

KEYWORD_SETS = {
    'digital media': ['media planning', 'media buying', 'campaign optimization', 'cross-functional collaboration', 'project management', 'agency coordination'],
    'email': ['email marketing', 'direct mail', 'deliverability', 'ESP', 'segmentation'],
    'analytics': ['GA4', 'funnel analysis', 'attribution', 'ROAS', 'CPL']
}


def score_keywords(job_description):
    kd = job_description.lower()
    found = set()
    for k, kws in KEYWORD_SETS.items():
        if k in kd:
            found.update(kws)
    # fallback: include some general keywords
    if not found:
        found.update(['campaign management', 'budget optimization', 'audience targeting'])
    return list(found)


def modify_text(original_text, job_description='', job_title='', company=''):
    keywords = score_keywords(job_description + ' ' + job_title + ' ' + company)
    lines = original_text.split('\n')
    out_lines = []
    for line in lines:
        out_lines.append(line)
        # naive injection: if a line looks like a bullet, add a keyword variant
        if line.strip().startswith('-') or line.strip().startswith('•') or line.strip().startswith('*') or (len(line.strip())>0 and line.strip()[0].isupper() and len(line.strip())<120 and ' ' in line.strip() and line.strip().endswith(')')==False):
            # add a short keyword parenthetical in some lines
            kw = keywords[len(out_lines) % len(keywords)]
            out_lines.append(f"• Optimized for {kw}")
    return '\n'.join(out_lines)
