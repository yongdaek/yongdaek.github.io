#!/usr/bin/env python3
"""
새 논문 추가 스크립트 (순수 파이썬, 설치 불필요).

사용법:  repo 루트(yongdaek.github.io)에서
    python3 add_pubs.py

동작:
  - new_publications.txt 를 읽어
  - content/publications/<slug>/index.md 를 생성 (없는 것만)
  - data/authors/<slug>.yaml 를 생성 (새 저자만, 이름 대문자 표시용)
  - 이미 있는 논문/저자는 건너뜀 → 기존 수작업 내용 보존
여러 번 다시 돌려도 안전합니다 (idempotent).
"""
import os, re, sys, unicodedata

INPUT = "new_publications.txt"
PUB   = "content/publications"
AUTH  = "data/authors"

def fold(s):
    return unicodedata.normalize('NFKD', s).encode('ascii','ignore').decode('ascii')

def paper_slug(title):
    s = re.sub(r'[^a-z0-9]+','-', fold(title).lower()).strip('-')
    return s[:60].strip('-')

def author_slug(name):
    s = fold(name).lower().replace('.','')
    return re.sub(r'[^a-z0-9]+','-', s).strip('-')

def yq(v):  # YAML 작은따옴표 인용
    return "'" + str(v).replace("'", "''") + "'"

def parse(path):
    txt = open(path, encoding='utf-8').read()
    blocks, cur = [], None
    for line in txt.splitlines():
        s = line.strip()
        if s.startswith('#'):
            continue
        if s.startswith('=== PAPER ==='):
            if cur is not None: blocks.append(cur)
            cur = {'authors':[], 'links':[], 'media':[]}
            continue
        if cur is None:
            continue
        m = re.match(r'([a-zA-Z]+)\s*:\s*(.*)$', line)
        if not m:
            continue
        k, v = m.group(1).lower(), m.group(2).strip()
        if k == 'authors':
            cur['authors'] = [a.strip() for a in v.split(';') if a.strip()]
        elif k == 'link':
            if '|' in v:
                nm, url = v.split('|', 1)
                nm, url = nm.strip(), url.strip()
                if url: cur['links'].append((nm or 'Link', url))
        elif k == 'media':
            for item in v.split(';'):
                item = item.strip()
                if item: cur['media'].append(item)
        else:
            cur[k] = v
    if cur is not None: blocks.append(cur)
    return [b for b in blocks if b.get('title')]

def main():
    if not os.path.isdir(PUB):
        sys.exit(f"'{PUB}' 없음. repo 루트에서 실행하세요.")
    if not os.path.exists(INPUT):
        sys.exit(f"'{INPUT}' 없음.")
    papers = parse(INPUT)
    if not papers:
        print("추가할 논문이 없습니다 (빈 입력)."); return

    created, skipped, new_authors = [], [], []
    for p in papers:
        slug = paper_slug(p['title'])
        folder = os.path.join(PUB, slug)
        if os.path.isdir(folder):
            skipped.append(p['title']); continue

        ptype = '2' if p.get('type','conference').lower().startswith('j') else '1'
        featured = str(p.get('featured','false')).lower() in ('true','yes','1')

        fm = ["---", f"title: {yq(p['title'])}", "authors:"]
        fm += [f"- {a}" for a in p['authors']]
        fm += [f"date: {yq(str(p.get('year','2026'))+'-01-01')}",
               f"publication: {yq(p.get('venue',''))}",
               "publication_types:", f"- '{ptype}'",
               "abstract: ''",
               f"featured: {'true' if featured else 'false'}"]
        if p['links']:
            fm.append("links:")
            for nm,url in p['links']:
                fm += [f"- name: {nm}", f"  url: {url}"]
        fm.append("---")

        body = [""]
        if p.get('status'):
            body += [f"**{p['status']}**", ""]
        if p.get('award'):
            body += [f"🏆 **{p['award']}**", ""]
        if p.get('impact'):
            body += ["## Impact", "", p['impact'], ""]
        if p['media']:
            body += ["## Media Coverage", ""]
            for m in p['media']:
                if '|' in m:
                    nm,url = [x.strip() for x in m.split('|',1)]
                    body.append(f"- [{nm}]({url})")
                else:
                    body.append(f"- {m}")
            body.append("")
        if p.get('cve'):
            body += ["## CVE", "", p['cve'], ""]

        os.makedirs(folder, exist_ok=True)
        with open(os.path.join(folder,"index.md"), "w", encoding='utf-8') as f:
            f.write("\n".join(fm) + "\n" + "\n".join(body))
        created.append((slug, p['title']))

        os.makedirs(AUTH, exist_ok=True)
        for a in p['authors']:
            ap = os.path.join(AUTH, f"{author_slug(a)}.yaml")
            if not os.path.exists(ap):
                with open(ap,"w",encoding='utf-8') as f:
                    f.write(f"name:\n  display: {a}\n")
                new_authors.append(author_slug(a))

    print(f"\n✅ 새로 추가: {len(created)}편")
    for slug,t in created: print(f"   + {t}\n     └ content/publications/{slug}/")
    if skipped:
        print(f"\n⏭  이미 있어서 건너뜀: {len(skipped)}편")
        for t in skipped: print(f"   - {t}")
    if new_authors:
        print(f"\n👤 새 저자 YAML: {len(new_authors)}명 ({', '.join(sorted(set(new_authors)))})")
    print("\n다음: hugo server 로 확인 → git add -A && git commit && git push")

if __name__ == "__main__":
    main()
