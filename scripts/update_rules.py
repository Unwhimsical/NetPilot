#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import re
import sys
import glob
import json
import hashlib
import shutil
import argparse
import requests
import datetime

# ========== 用户配置区 ==========
GITHUB_USERNAME = "Unwhimsical"
REPO_NAME = "NetPilot"
BRANCH = "main"

UPSTREAM_MODULE_SOURCES = {
    "direct": [
        "https://raw.githubusercontent.com/GMOogway/shadowrocket-rules/master/sr_direct_list.module",
    ],
    "proxy": [
        "https://raw.githubusercontent.com/GMOogway/shadowrocket-rules/master/sr_proxy_list.module",
        "https://raw.githubusercontent.com/LOWERTOP/Shadowrocket-First/main/Talkatone.sgmodule",
        # johnshall Shadowrocket-ADBlock-Rules-Forever（2026-11-15 加入）：取其中 PROXY 部分
        "https://johnshall.github.io/Shadowrocket-ADBlock-Rules-Forever/sr_top500_banlist_ad.conf",
        "https://johnshall.github.io/Shadowrocket-ADBlock-Rules-Forever/sr_cnip_ad.conf",
    ],
    "shield": [
        "https://raw.githubusercontent.com/huijingfei/Shadowrocket-Rules/refs/heads/main/sr_app_ad.module",
        "https://raw.githubusercontent.com/deezertidal/shadowrocket-rules/refs/heads/main/modules/startingad.module",
        "https://raw.githubusercontent.com/GMOogway/shadowrocket-rules/master/sr_reject_list.module",
        "https://raw.githubusercontent.com/Unwhimsical/NetPilot/refs/heads/main/modules/%E6%B5%8B%E8%AF%95.module",
        "https://raw.githubusercontent.com/LOWERTOP/Shadowrocket-First/main/TalkatoneAntiAds.list",
        # johnshall Shadowrocket-ADBlock-Rules-Forever（2026-11-15 加入）：仅去广告
        "https://johnshall.github.io/Shadowrocket-ADBlock-Rules-Forever/sr_ad_only.conf",
        # yfamilys.com（2026-11-15 加入）：原站 Cloudflare 拦 GitHub Actions 出口 IP，
        # 只能拉到验证页；2026-11-30 起改读仓库里的副本 modules/vendor/yfamilys/，
        # 副本每月 1 号由本鲸从原站拉最新版刷新。注意只能用模块直链。
        "https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/vendor/yfamilys/AdBlock.module",
        "https://raw.githubusercontent.com/Unwhimsical/NetPilot/main/modules/vendor/yfamilys/adultraplus.module",
    ],
}

UPSTREAM_JS_SOURCES = {
    "weibo_main.js": "https://raw.githubusercontent.com/zmqcherish/proxy-script/main/weibo_main.js",
    "weibo_launch.js": "https://raw.githubusercontent.com/zmqcherish/proxy-script/main/weibo_launch.js",
    "wechat_ad.js": "https://raw.githubusercontent.com/NobyDa/Script/master/QuantumultX/File/Wechat.js",
}

DIRECT_MODULE_PATH = "modules/NetPilot_Direct.module"
SHIELD_MODULE_PATH = "modules/NetPilot_Shield.module"
MAIN_CONFIG_PATH = "NetPilot Route.conf"
LOCAL_JS_DIR = "modules/local_js"
LOG_DIR = "logs"
BACKUP_DIR = "backups"
FLAGGED_DOMAINS_FILE = "config/flagged_domains.txt"
DIRECT_BLACKLIST_FILE = "config/direct_blacklist.txt"
DIRECT_WHITELIST_FILE = "config/direct_whitelist.txt"
SOURCE_HEALTH_FILE = "config/source_health.json"
DNS_LEAK_KEYWORDS_FILE = "config/dns_leak_keywords.txt"
MAX_LOG_FILES = 5
MAX_LOG_ITEMS = 5
MAX_BACKUP_DAYS = 7

FORCE_APPEND = True
SKIP_EXISTING_JS = True

FORCE_PROXY_DOMAINS = [
    # Siri / Apple Intelligence
    "siri.apple.com",
    "guzzoni.apple.com",
    "smoot.apple.com",
    "dejavu.apple.com",
    "sequoia.apple.com",
    "apple-relay.apple.com",
    "api-siri-prod.apple.com",
    "siri-common.apple.com",
]

SENSITIVE_KEYWORDS = [
    'bank', 'pay', 'unionpay', 'alipay', 'wechatpay',
    'icbc', 'ccb', 'boc', 'cmb', 'spdb', 'citic', 'cebbank',
    'cmbc', 'pingan', 'bocomm', 'psbc', 'cib', 'hxb', 'czbank',
    'cbhb', 'bosc', 'jsbchina', 'nbcb', 'njcb', 'hzbank'
]

DANGEROUS_HOSTNAME_KEYWORDS = [
    'ad', 'ads', 'track', 'log', 'sdk', 'push', 'stat', 'monitor',
    'analytics', 'crash', 'bugly', 'umeng', 'appsflyer', 'adjust'
]

DANGEROUS_JS_PATTERNS = [
    r'\$httpClient\.(get|post|put|delete)',
    r'\$task\.fetch',
    r'eval\(',
    r'new Function\(',
    r'device\.id',
    r'location\.',
    r'pasteboard',
    r'\$persistentStore\.write',
    r'\$prefs\.setValueForKey',
]

# ========== 工具函数 ==========
def fetch(url):
    print(f"Fetching: {url}")
    headers = {
        "User-Agent": "Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1",
        "Accept": "text/plain, */*; q=0.01",
        "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8",
        "Accept-Encoding": "gzip, deflate, br",
        "Connection": "keep-alive",
        "Referer": "https://yfamilys.com/",
    }
    session = requests.Session()
    try:
        if "yfamilys.com" in url:
            session.get("https://yfamilys.com/", headers=headers, timeout=20)
    except Exception:
        pass
    r = session.get(url, timeout=30, headers=headers)
    r.raise_for_status()
    return r.text

def clean_mitm(module_content):
    mitm_match = re.search(r'\[MITM\](.*?)(?=\[|$)', module_content, re.DOTALL)
    if not mitm_match:
        return module_content
    mitm_block = mitm_match.group(1)
    mitm_block = re.sub(r'(?im)^\s*ca-p12\s*=.*$', '', mitm_block)
    mitm_block = re.sub(r'(?im)^\s*ca-passphrase\s*=.*$', '', mitm_block)
    hostname_match = re.search(r'(?im)^\s*hostname\s*=\s*(.*)$', mitm_block)
    if hostname_match:
        hostnames = hostname_match.group(1).strip()
        if FORCE_APPEND and not hostnames.startswith('%APPEND%'):
            hostnames = '%APPEND% ' + hostnames
        mitm_block = re.sub(r'(?im)^\s*hostname\s*=.*$', f'hostname = {hostnames}', mitm_block)
    else:
        mitm_block += '\nhostname = %APPEND%\n'
    new_mitm = '[MITM]' + mitm_block.rstrip() + '\n'
    module_content = module_content[:mitm_match.start()] + new_mitm + module_content[mitm_match.end():]
    return module_content

def _normalize_rule_policy(line):
    """把规则的策略字段统一转大写（Reject -> REJECT、Proxy -> PROXY），其余部分原样保留。
    URL-REGEX 的正则里可能含逗号，策略取最后一个逗号后的字段。"""
    if line.startswith('URL-REGEX,'):
        body, sep, policy = line.rpartition(',')
        if sep and policy.strip():
            return body + ',' + policy.strip().upper()
        return line
    parts = line.split(',')
    if len(parts) >= 3:
        parts[2] = parts[2].strip().upper()
        return ','.join(parts)
    return line

def extract_rules(module_content, policy=None):
    rules = []
    for line in module_content.splitlines():
        line = line.strip()
        if line.startswith(('DOMAIN,', 'DOMAIN-SUFFIX,', 'DOMAIN-KEYWORD,', 'IP-CIDR,', 'IP-CIDR6,', 'USER-AGENT,', 'PROCESS-NAME,', 'URL-REGEX,')):
            if policy is None:
                rules.append(_normalize_rule_policy(line))
            else:
                # 策略按大小写不敏感匹配（如 johnshall 的 Reject / Proxy），抽出后统一转大写
                upper = line.upper()
                if upper.endswith(',' + policy) or (policy + ',') in upper:
                    rules.append(_normalize_rule_policy(line))
    return rules

def extract_url_rewrite(module_content):
    rewrite_lines = []
    in_rewrite = False
    for line in module_content.splitlines():
        if line.strip().startswith('[URL Rewrite]'):
            in_rewrite = True
            continue
        if in_rewrite and line.strip().startswith('['):
            break
        if in_rewrite and line.strip() and not line.strip().startswith('#'):
            rewrite_lines.append(line.strip())
    return rewrite_lines

def extract_scripts(module_content):
    scripts = []
    in_script = False
    for line in module_content.splitlines():
        if line.strip().startswith('[Script]'):
            in_script = True
            continue
        if in_script and line.strip().startswith('['):
            break
        if in_script and line.strip() and not line.strip().startswith('#'):
            scripts.append(line.strip())
    return scripts

def extract_mitm_hostnames(module_content):
    mitm_match = re.search(r'\[MITM\](.*?)(?=\[|$)', module_content, re.DOTALL)
    if not mitm_match:
        return ""
    mitm_block = mitm_match.group(1)
    hostname_match = re.search(r'(?im)^\s*hostname\s*=\s*(.*)$', mitm_block)
    if hostname_match:
        return hostname_match.group(1).strip()
    return ""

def is_sensitive_hostname(hostname):
    low = hostname.lower()
    return any(k in low for k in SENSITIVE_KEYWORDS)

def is_dangerous_hostname(hostname):
    low = hostname.lower()
    return any(k in low for k in DANGEROUS_HOSTNAME_KEYWORDS)

_MITM_HOSTNAME_RE = re.compile(r'^(\*\.)?[A-Za-z0-9]([A-Za-z0-9-]*[A-Za-z0-9])?(\.[A-Za-z0-9]([A-Za-z0-9-]*[A-Za-z0-9])?)+$')
_IPV4_HOSTNAME_RE = re.compile(r'^(\d{1,3}\.){3}\d{1,3}$')

def is_valid_mitm_hostname(hostname):
    """校验 MITM 解密域名格式（2026-11-30 瘦身 A）。

    合法：普通域名，或 *. 开头的单层通配（如 *.example.com）。
    拦截：纯 IP / IPv6、星号不在最前面（如 p*.x.com、*.x.*）、问号、
    首尾带 -/. 等永远匹配不上的脏数据。上游名单原样并进来时不校验，
    这些脏数据会一直攒着，实测线上 624 个里有 52 个。
    """
    h = hostname.strip()
    if not h or ' ' in h or _IPV4_HOSTNAME_RE.match(h):
        return False
    return bool(_MITM_HOSTNAME_RE.match(h))

def scan_js_content(js_content):
    risks = []
    for pattern in DANGEROUS_JS_PATTERNS:
        if re.search(pattern, js_content):
            risks.append(pattern)
    return risks

def load_keyword_list(file_path):
    """读取每行一个关键词的文件，忽略空行和整行注释。用于黑名单、DNS 泄漏关键词等。"""
    keywords = []
    if os.path.exists(file_path):
        with open(file_path, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith('#'):
                    keywords.append(line)
    return keywords

def load_whitelist_with_purpose(file_path):
    """
    读取白名单文件，返回 {域名: 用途} 字典。
    - 支持行内注释：# 后面的内容作为用途说明。
    - 整行以 # 开头的注释会被忽略。
    - 无注释的行，用途为空字符串。
    """
    result = {}
    if not os.path.exists(file_path):
        return result
    with open(file_path, 'r', encoding='utf-8') as f:
        for raw_line in f:
            line = raw_line.strip()
            if not line:
                continue
            # 整行注释，跳过
            if line.startswith('#'):
                continue
            # 拆分行内注释
            if '#' in line:
                domain_part, purpose_part = line.split('#', 1)
                domain = domain_part.strip()
                purpose = purpose_part.strip()
            else:
                domain = line
                purpose = ""
            if domain:
                result[domain] = purpose
    return result

def load_dns_leak_keywords():
    return load_keyword_list(DNS_LEAK_KEYWORDS_FILE)

def extract_domain_from_rule(rule):
    parts = rule.split(',')
    if len(parts) >= 2:
        return parts[1].strip().lower()
    return ""

def domain_match(domain, keyword):
    if not domain:
        return False
    domain = domain.lstrip('.')
    keyword = keyword.lower().lstrip('.')
    return domain == keyword or domain.endswith('.' + keyword)

def should_keep_direct(rule, blacklist, whitelist, force_proxy_domains):
    domain = extract_domain_from_rule(rule)
    low = rule.lower()
    if any(domain_match(domain, fp) for fp in force_proxy_domains):
        return False
    if any(domain_match(domain, kw) or kw in low for kw in whitelist):
        return True
    if any(domain_match(domain, kw) or kw in low for kw in blacklist):
        return False
    return True

def sort_rules(rules):
    order = ['DOMAIN', 'DOMAIN-SUFFIX', 'DOMAIN-KEYWORD', 'IP-CIDR6', 'IP-CIDR', 'USER-AGENT', 'PROCESS-NAME', 'URL-REGEX']
    type_map = {t: i for i, t in enumerate(order)}
    def get_rule_type(rule):
        return rule.split(',')[0] if ',' in rule else ''
    def key_func(rule):
        prefix = get_rule_type(rule)
        type_index = type_map.get(prefix, 99)
        return (type_index, rule)
    return sorted(rules, key=key_func)

def detect_rule_conflicts(rules):
    domain_map = {}
    conflicts = []
    for rule in rules:
        parts = rule.split(',')
        if len(parts) < 3:
            continue
        rule_type = parts[0].strip().upper()
        target = parts[1].strip().lower()
        policy = parts[2].strip().upper()
        if rule_type not in ('DOMAIN', 'DOMAIN-SUFFIX', 'DOMAIN-KEYWORD'):
            continue
        key = f"{rule_type}:{target}"
        if key not in domain_map:
            domain_map[key] = []
        domain_map[key].append(rule)
    for key, rule_list in domain_map.items():
        policies = set()
        for r in rule_list:
            policy = r.split(',')[2].strip().upper()
            policies.add(policy)
        if len(policies) > 1:
            conflicts.append({"key": key, "rules": rule_list})
    return conflicts

def detect_parent_child_conflicts(rules):
    domain_rules = []
    suffix_rules = []
    conflicts = []
    for rule in rules:
        parts = rule.split(',')
        if len(parts) < 3:
            continue
        rule_type = parts[0].strip().upper()
        target = parts[1].strip().lower()
        policy = parts[2].strip().upper()
        if rule_type == 'DOMAIN':
            domain_rules.append((target, rule, policy))
        elif rule_type == 'DOMAIN-SUFFIX':
            suffix_rules.append((target, rule, policy))
    for exact_domain, exact_rule, exact_policy in domain_rules:
        for suffix_domain, suffix_rule, suffix_policy in suffix_rules:
            if exact_domain == suffix_domain or exact_domain.endswith('.' + suffix_domain):
                if exact_policy != suffix_policy:
                    conflicts.append({
                        'exact_rule': exact_rule,
                        'suffix_rule': suffix_rule,
                        'exact_domain': exact_domain,
                        'suffix_domain': suffix_domain,
                        'description': f'DOMAIN {exact_domain} ({exact_policy}) 被 DOMAIN-SUFFIX {suffix_domain} ({suffix_policy}) 覆盖'
                    })
    return conflicts

def quality_check_rules(rules, label="rules"):
    valid = []
    invalid = []
    invalid_details = []
    valid_prefixes = (
        'DOMAIN,', 'DOMAIN-SUFFIX,', 'DOMAIN-KEYWORD,',
        'IP-CIDR,', 'IP-CIDR6,', 'USER-AGENT,',
        'PROCESS-NAME,', 'URL-REGEX,', 'GEOIP,',
    )
    valid_policies = ('DIRECT', 'PROXY', 'REJECT', 'REJECT-200', 'REJECT-DICT', 'REJECT-IMG', 'REJECT-NO-DROP')
    seen = set()
    for rule in rules:
        if not rule.strip():
            continue
        if not rule.startswith(valid_prefixes):
            invalid.append(rule)
            invalid_details.append((rule, "规则前缀不合法"))
            continue
        if rule.startswith('URL-REGEX,'):
            if ',' not in rule:
                invalid.append(rule)
                invalid_details.append((rule, "缺少策略字段"))
                continue
            rule_body, policy = rule.rsplit(',', 1)
            policy = policy.strip().upper()
        else:
            parts = rule.split(',')
            if len(parts) < 3:
                invalid.append(rule)
                invalid_details.append((rule, "缺少策略字段"))
                continue
            policy = parts[2].strip().upper()
        if policy not in valid_policies and not policy.startswith('REJECT'):
            invalid.append(rule)
            invalid_details.append((rule, f"策略 '{policy}' 不合法"))
            continue
        if rule in seen:
            invalid.append(rule)
            invalid_details.append((rule, "重复规则"))
            continue
        seen.add(rule)
        valid.append(rule)
    return valid, invalid, invalid_details

def deduplicate_rules(rules, label="规则"):
    """查重去重：同一域名、同一策略，只保留一条。
    处理三类重复（域名统一按小写比较）：
    1. 同类型、同域名、同策略的重复行（大小写不同也算重复）；
    2. DOMAIN 被同域名、同策略的 DOMAIN-SUFFIX 覆盖；
    3. 子域名规则被同策略的父级 DOMAIN-SUFFIX 覆盖。
    跨策略的绝不删除（那是冲突，留给冲突检测报告）。
    只处理 DOMAIN / DOMAIN-SUFFIX；DOMAIN-KEYWORD、IP-CIDR 等原样保留。
    返回 (去重后列表, 被删列表[(rule, 原因)])。"""
    suffix_index = set()
    parsed = []
    for rule in rules:
        parts = rule.split(',')
        if len(parts) < 3:
            parsed.append((rule, None, None, None))
            continue
        rtype = parts[0].strip().upper()
        domain = parts[1].strip().lower()
        policy = parts[2].strip().upper()
        if rtype == 'DOMAIN-SUFFIX':
            suffix_index.add((domain, policy))
        parsed.append((rule, rtype, domain, policy))

    def find_parent_suffix(domain, policy):
        labels = domain.split('.')
        for i in range(1, len(labels)):
            parent = '.'.join(labels[i:])
            if (parent, policy) in suffix_index:
                return parent
        return None

    seen_exact = set()
    deduped = []
    removed = []
    for rule, rtype, domain, policy in parsed:
        if rtype not in ('DOMAIN', 'DOMAIN-SUFFIX'):
            deduped.append(rule)
            continue
        key = (rtype, domain, policy)
        if key in seen_exact:
            removed.append((rule, "同类型同域名同策略重复"))
            continue
        seen_exact.add(key)
        if rtype == 'DOMAIN':
            if (domain, policy) in suffix_index:
                removed.append((rule, f"被同策略 DOMAIN-SUFFIX,{domain} 覆盖"))
                continue
            parent = find_parent_suffix(domain, policy)
            if parent:
                removed.append((rule, f"被同策略父级 DOMAIN-SUFFIX,{parent} 覆盖"))
                continue
        else:
            parent = find_parent_suffix(domain, policy)
            if parent:
                removed.append((rule, f"被同策略父级 DOMAIN-SUFFIX,{parent} 覆盖"))
                continue
        deduped.append(rule)
    return deduped, removed

def append_dedup_log(log_lines, removed, label):
    """把去重结果写入日志（只列前 20 条样例，避免日志爆炸）。"""
    if not removed:
        return
    log_lines.append(f"### 🧹 {label}去重删除（共 {len(removed)} 条）\n")
    log_lines.append("**处理动作**：同一域名、同一策略的重复规则已删除，只保留一条；跨策略的不删。\n")
    log_lines.append("<details>")
    log_lines.append("<summary>展开查看去重样例（前 20 条）</summary>\n")
    log_lines.append("```")
    for rule, reason in removed[:20]:
        log_lines.append(f"- {rule}  （{reason}）")
    if len(removed) > 20:
        log_lines.append(f"... 另有 {len(removed) - 20} 条未列出")
    log_lines.append("```")
    log_lines.append("</details>\n")

def test_rule_hit(domain, rules):
    domain = domain.lower()
    for rule in rules:
        parts = rule.split(',')
        if len(parts) < 3:
            continue
        rule_type = parts[0].strip().upper()
        target = parts[1].strip().lower()
        policy = parts[2].strip().upper()
        if rule_type == 'DOMAIN':
            if domain == target:
                return rule
        elif rule_type == 'DOMAIN-SUFFIX':
            if domain == target or domain.endswith('.' + target):
                return rule
        elif rule_type == 'DOMAIN-KEYWORD':
            if target in domain:
                return rule
    return None

# ========== 白名单豁免过滤 ==========
def filter_by_whitelist(rules, whitelist_dict, label="规则"):
    """
    对规则做白名单豁免：命中 direct_whitelist 的域名从列表中剔除。
    whitelist_dict: {域名: 用途} 字典。
    返回 (filtered_rules, removed_rules)
    removed_rules 是列表，每项为 (rule, matched_keyword, purpose) 元组。
    """
    filtered = []
    removed = []
    for rule in rules:
        domain = extract_domain_from_rule(rule)
        matched = None
        for kw in whitelist_dict:
            if domain_match(domain, kw):
                matched = kw
                break
        if matched:
            purpose = whitelist_dict.get(matched, "") or "（白名单自定义条目，未填写用途）"
            removed.append((rule, matched, purpose))
            continue
        filtered.append(rule)
    if removed:
        print(f"[白名单豁免] {label} 剔除 {len(removed)} 条命中白名单的规则")
    return filtered, removed

# ========== DNS 泄漏检测 ==========
def detect_dns_leak_risks(direct_rules, proxy_rules, main_config_path=MAIN_CONFIG_PATH):
    risks = []
    keywords = load_dns_leak_keywords()

    for rule in direct_rules:
        domain = extract_domain_from_rule(rule)
        if any(domain_match(domain, kw) or kw in domain for kw in keywords):
            risks.append({
                "type": "直连海外域名",
                "severity": "高",
                "description": f"直连规则包含海外域名: {rule}，可能导致 DNS 查询在本地解析，暴露访问记录。",
            })

    for rule in proxy_rules:
        if 'no-resolve' in rule.lower():
            risks.append({
                "type": "代理规则使用 no-resolve",
                "severity": "中",
                "description": f"代理规则带 no-resolve: {rule}，该域名的 DNS 将在本地解析，可能泄漏。",
            })

    if main_config_path and os.path.exists(main_config_path):
        with open(main_config_path, 'r', encoding='utf-8') as f:
            main_content = f.read()

        if re.search(r'^\s*dns-direct-system\s*=\s*true', main_content, re.MULTILINE | re.IGNORECASE):
            risks.append({
                "type": "dns-direct-system 开启",
                "severity": "中",
                "description": "主配置中 dns-direct-system = true，直连域名将使用系统 DNS，可能造成 DNS 泄漏。建议改为 false。",
            })

        dns_match = re.search(r'^\s*dns-server\s*=\s*(.*)', main_content, re.MULTILINE | re.IGNORECASE)
        if dns_match:
            dns_value = dns_match.group(1).strip()
            if not dns_value.startswith('https://'):
                risks.append({
                    "type": "DNS 非 DoH",
                    "severity": "高",
                    "description": f"主配置 dns-server 不是 DoH: {dns_value}，DNS 查询可能明文传输。",
                })

    return risks

# ========== 源健康监控 ==========
def load_source_health():
    if os.path.exists(SOURCE_HEALTH_FILE):
        with open(SOURCE_HEALTH_FILE, 'r', encoding='utf-8') as f:
            try:
                return json.load(f)
            except Exception:
                pass
    return {}

def save_source_health(health_data):
    os.makedirs(os.path.dirname(SOURCE_HEALTH_FILE), exist_ok=True)
    with open(SOURCE_HEALTH_FILE, 'w', encoding='utf-8') as f:
        json.dump(health_data, f, ensure_ascii=False, indent=2)

def get_beijing_now():
    tz = datetime.timezone(datetime.timedelta(hours=8))
    return datetime.datetime.now(tz).replace(tzinfo=None)

def get_health_status(consecutive_fail, last_success, last_fail):
    now = get_beijing_now()
    if consecutive_fail >= 3:
        return "unhealthy"
    if consecutive_fail >= 1:
        return "warning"
    if last_success:
        try:
            last_success_dt = datetime.datetime.strptime(last_success, "%Y-%m-%d %H:%M:%S")
            if (now - last_success_dt).days > 7:
                return "unhealthy"
        except Exception:
            pass
    return "healthy"

def update_source_health(url, success, error=None, health_data=None):
    if health_data is None:
        health_data = {}
    now = get_beijing_now().strftime("%Y-%m-%d %H:%M:%S")
    entry = health_data.get(url, {
        "total_success": 0,
        "total_fail": 0,
        "consecutive_fail": 0,
        "last_success": None,
        "last_fail": None,
        "last_error": None,
        "status": "healthy"
    })
    if success:
        entry["total_success"] += 1
        entry["consecutive_fail"] = 0
        entry["last_success"] = now
        entry["last_error"] = None
    else:
        entry["total_fail"] += 1
        entry["consecutive_fail"] += 1
        entry["last_fail"] = now
        entry["last_error"] = str(error) if error else "Unknown error"
    entry["status"] = get_health_status(entry["consecutive_fail"], entry["last_success"], entry["last_fail"])
    health_data[url] = entry
    return health_data

def render_health_summary(health_data, log_lines):
    log_lines.append("## 🩺 规则源健康状态\n")
    if not health_data:
        log_lines.append("暂无记录\n")
        return
    log_lines.append("<details>")
    log_lines.append(f"<summary>展开查看各上游源健康状态（共 {len(health_data)} 个源）</summary>\n")
    for url, entry in health_data.items():
        status_icon = {"healthy": "✅", "warning": "⚠️", "unhealthy": "❌"}.get(entry.get("status"), "❓")
        log_lines.append(
            f"- {status_icon} {url}\n"
            f"  - 成功 {entry.get('total_success', 0)} 次，失败 {entry.get('total_fail', 0)} 次，连续失败 {entry.get('consecutive_fail', 0)} 次\n"
            f"  - 最近成功: {entry.get('last_success') or '无'}\n"
            f"  - 最近失败: {entry.get('last_fail') or '无'} {('- ' + entry.get('last_error')) if entry.get('last_error') else ''}\n"
        )
    log_lines.append("</details>\n")

# ========== 日期目录工具 ==========
def get_date_paths(date_str):
    try:
        y, m, d = date_str.split('-')
        return y, m, d
    except Exception:
        now = get_beijing_now()
        return now.strftime('%Y'), now.strftime('%m'), now.strftime('%d')

def migrate_legacy_dirs():
    for base_dir in (LOG_DIR, BACKUP_DIR):
        if not os.path.isdir(base_dir):
            continue
        for entry in os.listdir(base_dir):
            entry_path = os.path.join(base_dir, entry)
            if not os.path.isdir(entry_path):
                continue
            if not re.match(r'^\d{4}-\d{2}-\d{2}$', entry):
                continue
            y, m, d = entry.split('-')
            new_dir = os.path.join(base_dir, y, m, d)
            if os.path.exists(new_dir):
                os.makedirs(new_dir, exist_ok=True)
                for item in os.listdir(entry_path):
                    src = os.path.join(entry_path, item)
                    dst = os.path.join(new_dir, item)
                    try:
                        if os.path.isfile(src) and not os.path.exists(dst):
                            shutil.move(src, dst)
                    except Exception as e:
                        print(f"迁移文件失败 {src} -> {dst}: {e}")
                try:
                    os.rmdir(entry_path)
                except Exception:
                    pass
            else:
                try:
                    os.makedirs(os.path.dirname(new_dir), exist_ok=True)
                    shutil.move(entry_path, new_dir)
                    print(f"Migrated {entry_path} -> {new_dir}")
                except Exception as e:
                    print(f"迁移目录失败 {entry_path} -> {new_dir}: {e}")

# ========== 版本化备份 ==========
def backup_file(src_path, backup_subdir):
    if not os.path.exists(src_path):
        return None
    os.makedirs(backup_subdir, exist_ok=True)
    timestamp = get_beijing_now().strftime('%H%M%S')
    filename = os.path.basename(src_path)
    stem, ext = os.path.splitext(filename)
    backup_path = os.path.join(backup_subdir, f"{stem}_{timestamp}{ext}")
    shutil.copy2(src_path, backup_path)
    print(f"Backed up {filename} to {backup_path}")
    return backup_path

def backup_module_file(src_path, backup_subdir):
    return backup_file(src_path, backup_subdir)

def cleanup_old_backups(backup_dir, keep_days=MAX_BACKUP_DAYS):
    if not os.path.isdir(backup_dir):
        return
    cutoff = get_beijing_now() - datetime.timedelta(days=keep_days)
    for year in os.listdir(backup_dir):
        year_path = os.path.join(backup_dir, year)
        if not os.path.isdir(year_path) or not re.match(r'^\d{4}$', year):
            continue
        for month in os.listdir(year_path):
            month_path = os.path.join(year_path, month)
            if not os.path.isdir(month_path) or not re.match(r'^\d{2}$', month):
                continue
            for day in os.listdir(month_path):
                day_path = os.path.join(month_path, day)
                if not os.path.isdir(day_path) or not re.match(r'^\d{2}$', day):
                    continue
                try:
                    dir_date = datetime.datetime.strptime(f"{year}-{month}-{day}", '%Y-%m-%d')
                    if dir_date < cutoff:
                        shutil.rmtree(day_path)
                        print(f"Removed old backup directory: {day_path}")
                except Exception:
                    continue
            try:
                if not os.listdir(month_path):
                    os.rmdir(month_path)
            except Exception:
                pass
        try:
            if not os.listdir(year_path):
                os.rmdir(year_path)
        except Exception:
            pass

# ========== 健康检查模块 ==========
def health_check_module(module_content, label, min_rules=50, max_rules=2_000_000, max_file_size_mb=50):
    if not module_content or not module_content.strip():
        return False, f"{label}: 模块内容为空"
    if '[Rule]' not in module_content:
        return False, f"{label}: 缺少 [Rule] 段"
    rules = extract_rules(module_content)
    rule_count = len(rules)
    if rule_count < min_rules:
        return False, f"{label}: 规则数量过少 ({rule_count} < {min_rules})"
    if rule_count > max_rules:
        return False, f"{label}: 规则数量过多 ({rule_count} > {max_rules})"
    file_size = len(module_content.encode('utf-8'))
    if file_size > max_file_size_mb * 1024 * 1024:
        return False, f"{label}: 模块文件过大 ({file_size / 1024 / 1024:.1f} MB)"
    return True, f"{label}: 健康检查通过（{rule_count} 条规则，{file_size / 1024 / 1024:.1f} MB）"

# ========== 规则命中查询 CLI ==========
def query_rule_hit(domain, direct_module_path, shield_module_path):
    print(f"\n=== 规则命中查询: {domain} ===")
    result = {"domain": domain, "matches": []}
    if os.path.exists(direct_module_path):
        with open(direct_module_path, 'r', encoding='utf-8') as f:
            direct_content = f.read()
        direct_rules = extract_rules(direct_content)
        direct_rules = sort_rules(direct_rules)
        hit = test_rule_hit(domain, direct_rules)
        if hit:
            policy = hit.split(',')[2].strip().upper()
            result["matches"].append({"module": "Direct", "rule": hit, "policy": policy})
            result["final_policy"] = policy
            result["final_module"] = "Direct"
            print(f"✅ 直连模块命中: {hit}")
            print(f"   最终策略: {policy}")
            return result
    if os.path.exists(shield_module_path):
        with open(shield_module_path, 'r', encoding='utf-8') as f:
            shield_content = f.read()
        shield_rules = extract_rules(shield_content)
        proxy_rules = [r for r in shield_rules if not is_reject_rule(r)]
        reject_rules = [r for r in shield_rules if is_reject_rule(r)]
        proxy_rules = sort_rules(proxy_rules)
        hit = test_rule_hit(domain, proxy_rules)
        if hit:
            policy = hit.split(',')[2].strip().upper()
            result["matches"].append({"module": "Shield-Proxy", "rule": hit, "policy": policy})
            result["final_policy"] = policy
            result["final_module"] = "Shield-Proxy"
            print(f"✅ Shield 代理规则命中: {hit}")
            print(f"   最终策略: {policy}")
            return result
        reject_rules = sort_rules(reject_rules)
        hit = test_rule_hit(domain, reject_rules)
        if hit:
            policy = hit.split(',')[2].strip().upper()
            result["matches"].append({"module": "Shield-Adblock", "rule": hit, "policy": policy})
            result["final_policy"] = policy
            result["final_module"] = "Shield-Adblock"
            print(f"✅ Shield 去广告规则命中: {hit}")
            print(f"   最终策略: {policy}")
            return result
    result["final_policy"] = "FINAL（默认策略，通常为 PROXY）"
    result["final_module"] = "Final"
    print(f"⚠️ 未命中任何明确规则，走 FINAL 兜底策略（通常为 PROXY）")
    return result

# ========== 变更报告 ==========
def generate_change_report(current_date, log_lines, direct_stats, proxy_stats, reject_stats, conflicts, parent_child_conflicts, quality_issues, health_data, dns_risks=None):
    report = []
    report.append(f"# 变更报告 {current_date}\n")
    report.append(f"生成时间：{get_beijing_now().strftime('%Y-%m-%d %H:%M:%S')}\n")
    report.append("---\n")
    report.append("## 直连模块\n")
    report.append(f"- 原有规则数：{direct_stats.get('original', 0)}")
    report.append(f"- 新增规则数：{direct_stats.get('added', 0)}")
    report.append(f"- 过滤海外规则：{direct_stats.get('filtered', 0)}")
    report.append(f"- 去重删除：{direct_stats.get('deduped', 0)}")
    report.append(f"- 最终规则数：{direct_stats.get('final', 0)}\n")
    report.append("## 代理模块\n")
    report.append(f"- 原有规则数：{proxy_stats.get('original', 0)}")
    report.append(f"- 新增规则数：{proxy_stats.get('added', 0)}")
    report.append(f"- 去重删除：{proxy_stats.get('deduped', 0)}")
    report.append(f"- 最终规则数：{proxy_stats.get('final', 0)}\n")
    report.append("## 去广告模块\n")
    report.append(f"- 原有规则数：{reject_stats.get('original', 0)}")
    report.append(f"- 新增规则数：{reject_stats.get('added', 0)}")
    report.append(f"- 去重删除：{reject_stats.get('deduped', 0)}")
    report.append(f"- 最终规则数：{reject_stats.get('final', 0)}\n")
    report.append("## 规则冲突检测\n")
    if conflicts:
        report.append(f"检测到 {len(conflicts)} 组同域名策略冲突：\n")
        for c in conflicts[:10]:
            report.append(f"- {c['key']}")
            for r in c['rules']:
                report.append(f"  - {r}")
    else:
        report.append("未检测到同域名策略冲突。\n")
    report.append("## 父子域冲突检测\n")
    if parent_child_conflicts:
        report.append(f"检测到 {len(parent_child_conflicts)} 组父子域冲突：\n")
        for c in parent_child_conflicts[:10]:
            report.append(f"- {c['description']}")
    else:
        report.append("未检测到父子域冲突。\n")
    report.append("## 质量检查\n")
    if quality_issues:
        report.append(f"发现 {len(quality_issues)} 条异常规则：\n")
        for q in quality_issues[:20]:
            report.append(f"- {q}")
    else:
        report.append("所有规则格式正常。\n")
    report.append("## 规则源健康状态\n")
    if health_data:
        for url, entry in health_data.items():
            status_icon = {"healthy": "✅", "warning": "⚠️", "unhealthy": "❌"}.get(entry.get("status"), "❓")
            report.append(f"- {status_icon} {url} (成功 {entry.get('total_success', 0)}, 失败 {entry.get('total_fail', 0)}, 连续失败 {entry.get('consecutive_fail', 0)})")
    else:
        report.append("暂无记录\n")
    report.append("## DNS 泄漏风险\n")
    if dns_risks:
        for risk in dns_risks:
            report.append(f"- **{risk['severity']}风险 - {risk['type']}**")
            report.append(f"  {risk['description']}\n")
    else:
        report.append("未发现明显的 DNS 泄漏风险。\n")
    report.append("---\n")
    report.append("详细日志请查看同目录下的 update 日志文件。\n")
    log_subdir = get_log_dir(current_date)
    report_path = os.path.join(log_subdir, "change_report.md")
    os.makedirs(os.path.dirname(report_path), exist_ok=True)
    with open(report_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(report))
    print(f"Change report saved to {report_path}")

# ========== 其他辅助函数 ==========
def load_blacklisted_hostnames():
    blacklisted = set()
    if os.path.exists(FLAGGED_DOMAINS_FILE):
        with open(FLAGGED_DOMAINS_FILE, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith('#'):
                    continue
                if '#black' in line:
                    domain = line.split('#')[0].strip()
                    if domain:
                        blacklisted.add(domain)
    return blacklisted

def load_existing_flagged_domains():
    domains = set()
    if os.path.exists(FLAGGED_DOMAINS_FILE):
        with open(FLAGGED_DOMAINS_FILE, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith('#'):
                    continue
                domain = line.split('#')[0].strip()
                if domain:
                    domains.add(domain)
    return domains

def update_flagged_domains_file(new_dangerous_domains):
    os.makedirs(os.path.dirname(FLAGGED_DOMAINS_FILE), exist_ok=True)
    existing_blacklisted = load_blacklisted_hostnames()
    existing_domains = load_existing_flagged_domains()
    all_domains = existing_domains | set(new_dangerous_domains)
    header = "# 危险域名标记文件\n"
    header += "# 在要拉黑的域名后面添加 #black 标记，然后手动运行脚本即可生效\n"
    header += "# 示例：ad.12306.cn #black\n"
    header += "# 未标记的域名默认保留，且不会在日志中重复提示\n\n"
    body_lines = []
    for domain in sorted(all_domains):
        if domain in existing_blacklisted:
            body_lines.append(f"{domain} #black")
        else:
            body_lines.append(domain)
    with open(FLAGGED_DOMAINS_FILE, 'w', encoding='utf-8') as f:
        f.write(header)
        f.write('\n'.join(body_lines))
        f.write('\n')

# ========== 日志目录（年/月/日） ==========
def get_log_dir(current_date):
    y, m, d = get_date_paths(current_date)
    log_subdir = os.path.join(LOG_DIR, y, m, d)
    os.makedirs(log_subdir, exist_ok=True)
    return log_subdir

def get_log_file_path(current_date):
    log_subdir = get_log_dir(current_date)
    existing_logs = sorted(glob.glob(os.path.join(log_subdir, "update*.md")))
    count = len(existing_logs)
    if count >= MAX_LOG_FILES:
        oldest = existing_logs[0]
        os.remove(oldest)
        existing_logs = sorted(glob.glob(os.path.join(log_subdir, "update*.md")))
        max_num = 0
        for f in existing_logs:
            name = os.path.basename(f)
            if name == "update.md":
                num = 1
            else:
                m = re.search(r'update_(\d+)\.md', name)
                num = int(m.group(1)) if m else 0
            if num > max_num:
                max_num = num
        next_num = max_num + 1
    else:
        existing_nums = set()
        for f in existing_logs:
            name = os.path.basename(f)
            if name == "update.md":
                existing_nums.add(1)
            else:
                m = re.search(r'update_(\d+)\.md', name)
                if m:
                    existing_nums.add(int(m.group(1)))
        next_num = 1
        while next_num in existing_nums:
            next_num += 1
    if next_num == 1:
        return os.path.join(log_subdir, "update.md")
    return os.path.join(log_subdir, f"update_{next_num}.md")

def cleanup_legacy_log_files(log_dir):
    if not os.path.isdir(log_dir):
        return
    for filename in os.listdir(log_dir):
        full_path = os.path.join(log_dir, filename)
        if os.path.isfile(full_path) and filename.startswith("update_") and filename.endswith(".md"):
            os.remove(full_path)

def get_today_stats_path(current_date):
    return os.path.join(get_log_dir(current_date), "today_stats.json")

def load_today_stats(current_date):
    stats_path = get_today_stats_path(current_date)
    if os.path.exists(stats_path):
        with open(stats_path, 'r', encoding='utf-8') as f:
            try:
                return json.load(f)
            except Exception:
                pass
    return {"added_direct": 0, "added_proxy": 0, "added_reject": 0}

def save_today_stats(current_date, stats):
    stats_path = get_today_stats_path(current_date)
    os.makedirs(os.path.dirname(stats_path), exist_ok=True)
    with open(stats_path, 'w', encoding='utf-8') as f:
        json.dump(stats, f, ensure_ascii=False, indent=2)

def update_readme(direct_total, proxy_total, reject_total, added_direct, added_proxy, added_reject, current_date):
    readme_path = "README.md"
    if not os.path.exists(readme_path):
        return
    with open(readme_path, "r", encoding="utf-8") as f:
        content = f.read()
    stats_text = (
        f"## 📊 更新统计\n"
        f"- 更新时间：{current_date}\n"
        f"- 直连规则总数：**{direct_total}**（今日新增 {added_direct} 条）\n"
        f"- 代理规则总数：**{proxy_total}**（今日新增 {added_proxy} 条）\n"
        f"- 去广告规则总数：**{reject_total}**（今日新增 {added_reject} 条）\n"
    )
    new_block = f"<!-- STATS_START -->\n{stats_text}\n<!-- STATS_END -->"
    pattern = re.compile(r"<!-- STATS_START -->.*?<!-- STATS_END -->", re.DOTALL)
    content = pattern.sub("", content)
    content = re.sub(r"\n{3,}", "\n\n", content).strip()
    heading = "## 🔄 更新机制"
    if heading in content:
        parts = content.split(heading, 1)
        before = parts[0] + heading + "\n\n"
        after = parts[1].lstrip('\n')
        content = before + new_block + "\n\n" + after
    else:
        content += "\n\n" + new_block + "\n"
    with open(readme_path, "w", encoding="utf-8") as f:
        f.write(content)
    print("README updated.")

# ========== JS 脚本本地化 ==========
def localize_scripts(scripts, local_js_dir, download_log, script_blacklist):
    os.makedirs(local_js_dir, exist_ok=True)
    updated_scripts = []
    url_to_local = {}
    filename_to_hash = {}

    for script_line in scripts:
        m = re.search(r'script-path=([^,\s]+)', script_line)
        if not m:
            updated_scripts.append(script_line)
            continue

        original_url = m.group(1)

        if original_url in url_to_local:
            new_line = script_line.replace(original_url, url_to_local[original_url])
            updated_scripts.append(new_line)
            continue

        raw_filename = original_url.split('/')[-1]
        if '?' in raw_filename:
            raw_filename = raw_filename.split('?')[0]
        if not raw_filename:
            raw_filename = "script.js"

        if raw_filename in script_blacklist:
            download_log.append(f"⛔ {raw_filename} 已被拉黑，跳过")
            continue

        try:
            content = fetch(original_url)
        except Exception as e:
            download_log.append(f"❌ {raw_filename} 下载失败，已丢弃引用（下次会重试）: {e}")
            continue

        content_hash = hashlib.sha256(content.encode('utf-8')).hexdigest()[:12]

        stem, ext = os.path.splitext(raw_filename)
        if not ext:
            ext = ".js"
        if not stem:
            stem = "script"

        final_name = raw_filename
        if final_name in filename_to_hash:
            if filename_to_hash[final_name] == content_hash:
                pass
            else:
                counter = 2
                while True:
                    candidate = f"{stem}_{counter}{ext}"
                    if candidate not in filename_to_hash:
                        final_name = candidate
                        break
                    if filename_to_hash[candidate] == content_hash:
                        final_name = candidate
                        break
                    counter += 1

        filename_to_hash[final_name] = content_hash
        local_path = os.path.join(local_js_dir, final_name)

        need_write = True
        if os.path.exists(local_path):
            try:
                with open(local_path, 'r', encoding='utf-8') as f:
                    existing = f.read()
                if hashlib.sha256(existing.encode('utf-8')).hexdigest()[:12] == content_hash:
                    need_write = False
            except Exception:
                pass

        if need_write:
            with open(local_path, 'w', encoding='utf-8') as f:
                f.write(content)
            if final_name == raw_filename:
                download_log.append(f"✅ {final_name} 下载成功")
            else:
                download_log.append(f"✅ {final_name} 下载成功（同名冲突，重命名）")
        else:
            download_log.append(f"⏭️ {final_name} 内容未变，跳过写入")

        risks = scan_js_content(content)
        if risks:
            download_log.append(f"⚠️ {final_name} 可疑模式: {', '.join(risks[:3])}")

        local_url = f"https://raw.githubusercontent.com/{GITHUB_USERNAME}/{REPO_NAME}/{BRANCH}/{LOCAL_JS_DIR}/{final_name}"
        url_to_local[original_url] = local_url

        new_line = script_line.replace(original_url, local_url)
        updated_scripts.append(new_line)

    return updated_scripts

def merge_unique(original_list, new_list):
    seen = set(original_list)
    result = original_list.copy()
    for item in new_list:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result

def is_reject_rule(rule):
    return bool(re.search(r',REJECT(-[A-Z]+)?', rule))

def get_added_items(original_list, new_list):
    original_set = set(original_list)
    added = []
    for item in new_list:
        if item not in original_set:
            added.append(item)
    return added

def parse_args():
    parser = argparse.ArgumentParser(description="NetPilot 规则自动更新与查询工具")
    parser.add_argument("--query-domain", type=str, default=None, help="查询指定域名的最终命中策略")
    return parser.parse_args()

def main():
    args = parse_args()
    if args.query_domain:
        query_rule_hit(args.query_domain, DIRECT_MODULE_PATH, SHIELD_MODULE_PATH)
        return 0

    now = get_beijing_now()
    current_time = now.strftime('%Y-%m-%d %H:%M:%S 北京时间')
    current_date = now.strftime('%Y-%m-%d')

    migrate_legacy_dirs()
    cleanup_legacy_log_files(LOG_DIR)

    today_stats = load_today_stats(current_date)
    blacklisted_hostnames = load_blacklisted_hostnames()
    existing_flagged = load_existing_flagged_domains()
    direct_blacklist = load_keyword_list(DIRECT_BLACKLIST_FILE)

    # 读取白名单：字典形式，键为域名，值为行内注释中的用途说明
    direct_whitelist_dict = load_whitelist_with_purpose(DIRECT_WHITELIST_FILE)
    # 用于匹配和过滤时使用键列表
    direct_whitelist = list(direct_whitelist_dict.keys())

    health_data = load_source_health()

    added_direct_rules = []
    added_proxy_rules = []
    added_reject_rules = []
    sorted_direct_rules = []
    sorted_proxy_rules = []
    sorted_reject_rules = []
    direct_health_ok = False

    direct_stats = {}
    proxy_stats = {}
    reject_stats = {}
    all_conflicts = []
    all_parent_child_conflicts = []
    all_quality_issues = []
    health_checks = []

    log_lines = []
    log_lines.append(f"# 更新日志 {current_date}\n")
    log_lines.append(f"**运行时间**: {current_time}\n")
    log_lines.append("---\n")

    # ========== 版本化备份（含主规则） ==========
    y, m, d = get_date_paths(current_date)
    backup_subdir = os.path.join(BACKUP_DIR, y, m, d)
    backup_module_file(DIRECT_MODULE_PATH, backup_subdir)
    backup_module_file(SHIELD_MODULE_PATH, backup_subdir)
    backup_module_file(MAIN_CONFIG_PATH, backup_subdir)
    cleanup_old_backups(BACKUP_DIR)

    # ========== 处理直连模块 ==========
    print("=== Processing Direct Module ===")
    log_lines.append("## 直连模块\n")
    direct_source_status = []
    if UPSTREAM_MODULE_SOURCES["direct"]:
        original_direct_rules = []
        if os.path.exists(DIRECT_MODULE_PATH):
            with open(DIRECT_MODULE_PATH, 'r', encoding='utf-8') as f:
                original_direct_content = f.read()
            original_direct_rules = extract_rules(original_direct_content)

        new_direct_rules = []
        for url in UPSTREAM_MODULE_SOURCES["direct"]:
            try:
                content = fetch(url)
                content = clean_mitm(content)
                new_direct_rules.extend(extract_rules(content, 'DIRECT'))
                direct_source_status.append(f"✅ {url}")
                health_data = update_source_health(url, success=True, health_data=health_data)
            except Exception as e:
                direct_source_status.append(f"❌ {url} - {e}")
                health_data = update_source_health(url, success=False, error=e, health_data=health_data)

        merged_direct_rules = merge_unique(original_direct_rules, new_direct_rules)

        filtered_rules = []
        filtered_details = []
        for rule in merged_direct_rules:
            domain = extract_domain_from_rule(rule)
            low = rule.lower()

            if any(domain_match(domain, fp) for fp in FORCE_PROXY_DOMAINS):
                filtered_details.append((rule, "强制代理域名"))
                continue

            if any(domain_match(domain, kw) or kw in low for kw in direct_whitelist):
                filtered_rules.append(rule)
                continue

            for kw in direct_blacklist:
                if domain_match(domain, kw) or kw in low:
                    filtered_details.append((rule, kw))
                    break
            else:
                filtered_rules.append(rule)

        filtered_out = len(filtered_details)
        valid_direct, invalid_direct, invalid_direct_details = quality_check_rules(filtered_rules, "直连规则")
        all_quality_issues.extend([(rule, reason) for rule, reason in invalid_direct_details])

        valid_direct, dedup_direct = deduplicate_rules(valid_direct, "直连规则")

        direct_conflicts = detect_rule_conflicts(valid_direct)
        direct_parent_child = detect_parent_child_conflicts(valid_direct)
        all_conflicts.extend(direct_conflicts)
        all_parent_child_conflicts.extend(direct_parent_child)

        added_direct_rules = get_added_items(original_direct_rules, valid_direct)
        sorted_direct_rules = sort_rules(valid_direct)

        direct_stats = {
            'original': len(original_direct_rules),
            'added': len(added_direct_rules),
            'filtered': filtered_out,
            'deduped': len(dedup_direct),
            'final': len(sorted_direct_rules)
        }

        if filtered_details:
            log_lines.append(f"### 🔍 过滤海外/强制代理直连规则（共 {filtered_out} 条）\n")
            log_lines.append("**原因**：规则域名匹配海外黑名单关键词，或属于强制代理域名（如定位模块）。\n")
            log_lines.append("<details>")
            log_lines.append(f"<summary>展开查看被过滤规则及命中关键词</summary>\n")
            log_lines.append("```")
            for rule, kw in filtered_details:
                log_lines.append(f"- {rule}  (命中: {kw})")
            log_lines.append("```")
            log_lines.append("</details>\n")

        if invalid_direct_details:
            log_lines.append(f"### ❌ 直连规则质量检查异常（共 {len(invalid_direct_details)} 条）\n")
            log_lines.append("**处理动作**：异常规则已从最终模块中移除。\n")
            log_lines.append("<details>")
            log_lines.append(f"<summary>展开查看异常规则及原因</summary>\n")
            log_lines.append("```")
            for rule, reason in invalid_direct_details:
                log_lines.append(f"- {rule}  (原因: {reason})")
            log_lines.append("```")
            log_lines.append("</details>\n")

        append_dedup_log(log_lines, dedup_direct, "直连规则")

        if direct_conflicts:
            log_lines.append(f"### ⚠️ 直连模块同域名策略冲突（共 {len(direct_conflicts)} 组）\n")
            log_lines.append("**判断依据**：同一域名出现多个规则，且策略不同。\n")
            log_lines.append("**处理动作**：排序后靠前的规则优先生效，后续冲突规则不会影响最终策略，但已记录。\n")
            log_lines.append("<details>")
            log_lines.append(f"<summary>展开查看冲突详情</summary>\n")
            for c in direct_conflicts:
                log_lines.append(f"**{c['key']}**")
                log_lines.append("```")
                for r in c['rules']:
                    log_lines.append(f"- {r}")
                log_lines.append("```")
            log_lines.append("</details>\n")

        if direct_parent_child:
            log_lines.append(f"### ⚠️ 直连模块父子域冲突（共 {len(direct_parent_child)} 组）\n")
            log_lines.append("**判断依据**：DOMAIN 规则被 DOMAIN-SUFFIX 规则覆盖且策略不同。\n")
            log_lines.append("**处理动作**：排序后 DOMAIN 规则在前，将优先生效。\n")
            log_lines.append("<details>")
            log_lines.append(f"<summary>展开查看冲突详情</summary>\n")
            for c in direct_parent_child:
                log_lines.append(f"- {c['description']}")
            log_lines.append("</details>\n")

        log_lines.append("### 上游源状态\n")
        log_lines.extend([f"- {status}" for status in direct_source_status])
        log_lines.append(f"\n**原有规则数**: {len(original_direct_rules)}")
        log_lines.append(f"**新增规则数**: {len(added_direct_rules)}")
        log_lines.append(f"**更新后总数**: {len(sorted_direct_rules)}\n")
        if added_direct_rules:
            log_lines.append("#### 新增规则明细\n")
            log_lines.append("<details>")
            log_lines.append(f"<summary>展开查看新增规则（共 {len(added_direct_rules)} 条）</summary>\n")
            log_lines.append("```")
            log_lines.extend(added_direct_rules)
            log_lines.append("```")
            log_lines.append("</details>\n")

        direct_parts = [
            "#!name=NetPilot Direct",
            f"#!desc=直连规则总数: {len(sorted_direct_rules)}",
            "# 描述：国内直连规则，自动更新",
            f"# 更新时间: {current_time}",
            f"# 直连规则总数: {len(sorted_direct_rules)}",
            "[Rule]"
        ]
        direct_parts.append("\n".join(f"DOMAIN-SUFFIX,{d},PROXY" for d in FORCE_PROXY_DOMAINS))
        direct_parts.append("\n".join(sorted_direct_rules))
        direct_parts.append("GEOIP,CN,DIRECT")
        direct_module = "\n\n".join(direct_parts) + "\n"

        direct_health_ok, direct_health_msg = health_check_module(direct_module, "直连模块", min_rules=50)
        health_checks.append(direct_health_msg)
        log_lines.append(f"🩺 {direct_health_msg}\n")

        if direct_health_ok:
            os.makedirs(os.path.dirname(DIRECT_MODULE_PATH), exist_ok=True)
            with open(DIRECT_MODULE_PATH, 'w', encoding='utf-8') as f:
                f.write(direct_module)
            log_lines.append(f"✅ 直连模块已写入，共 {len(sorted_direct_rules)} 条规则\n")
            print("Direct module written.")
        else:
            log_lines.append("⚠️ 直连模块健康检查未通过，已保留原文件\n")
    else:
        log_lines.append("无直连上游源，跳过直连模块更新。\n")

    # ========== 处理去广告+代理模块 (Shield) ==========
    print("=== Processing Shield Module ===")
    log_lines.append("## 代理分流模块\n")
    original_proxy_rules = []
    original_reject_rules = []
    original_rewrites = []
    original_scripts = []
    original_hostnames = ""
    if os.path.exists(SHIELD_MODULE_PATH):
        with open(SHIELD_MODULE_PATH, 'r', encoding='utf-8') as f:
            original_shield_content = f.read()
        all_original_rules = extract_rules(original_shield_content)
        for rule in all_original_rules:
            if is_reject_rule(rule):
                original_reject_rules.append(rule)
            else:
                original_proxy_rules.append(rule)
        original_rewrites = extract_url_rewrite(original_shield_content)
        original_scripts = extract_scripts(original_shield_content)
        original_hostnames = extract_mitm_hostnames(original_shield_content)
        print("Loaded existing shield module content for merging.")
    else:
        print("No existing shield module found; creating new one.")

    proxy_source_status = []
    new_proxy_rules = []
    for url in UPSTREAM_MODULE_SOURCES.get("proxy", []):
        try:
            content = fetch(url)
            content = clean_mitm(content)
            new_proxy_rules.extend(extract_rules(content, 'PROXY'))
            proxy_source_status.append(f"✅ {url}")
            health_data = update_source_health(url, success=True, health_data=health_data)
        except Exception as e:
            proxy_source_status.append(f"❌ {url} - {e}")
            health_data = update_source_health(url, success=False, error=e, health_data=health_data)

    shield_source_status = []
    new_reject_rules = []
    new_rewrites = []
    new_scripts = []
    new_hostnames_set = set()
    for url in UPSTREAM_MODULE_SOURCES.get("shield", []):
        try:
            content = fetch(url)
            content = clean_mitm(content)
            new_reject_rules.extend(extract_rules(content, 'REJECT'))
            new_reject_rules.extend(extract_rules(content, 'REJECT-200'))
            new_reject_rules.extend(extract_rules(content, 'REJECT-DICT'))
            new_reject_rules.extend(extract_rules(content, 'REJECT-IMG'))
            new_reject_rules.extend(extract_rules(content, 'REJECT-NO-DROP'))
            new_rewrites.extend(extract_url_rewrite(content))
            new_scripts.extend(extract_scripts(content))
            upstream_hostnames = extract_mitm_hostnames(content)
            if upstream_hostnames:
                clean_hostnames = upstream_hostnames.replace('%APPEND%', '').strip()
                if clean_hostnames:
                    for h in clean_hostnames.split(','):
                        h = h.strip()
                        if h:
                            new_hostnames_set.add(h)
            shield_source_status.append(f"✅ {url}")
            health_data = update_source_health(url, success=True, health_data=health_data)
        except Exception as e:
            shield_source_status.append(f"❌ {url} - {e}")
            health_data = update_source_health(url, success=False, error=e, health_data=health_data)

    merged_proxy_rules = merge_unique(original_proxy_rules, new_proxy_rules)
    merged_reject_rules = merge_unique(original_reject_rules, new_reject_rules)
    merged_rewrites = merge_unique(original_rewrites, new_rewrites)
    merged_scripts = merge_unique(original_scripts, new_scripts)
    # 2026-11-30 瘦身 A：脚本全量去重。merge_unique 只拦“新”重复，不清旧文件里
    # 已有的重复（实测线上 7,845 行里 7,455 行逐字重复），这里对合并结果整体去重，
    # 既一次性清理旧重复，也防以后复发。
    merged_scripts = list(dict.fromkeys(merged_scripts))

    # 白名单豁免
    merged_proxy_rules, whitelist_removed_proxy = filter_by_whitelist(merged_proxy_rules, direct_whitelist_dict, "代理规则")
    merged_reject_rules, whitelist_removed_reject = filter_by_whitelist(merged_reject_rules, direct_whitelist_dict, "去广告规则")

    if whitelist_removed_proxy:
        log_lines.append(f"### 🛡️ 白名单豁免（代理规则，共 {len(whitelist_removed_proxy)} 条）\n")
        log_lines.append("**原因**：这些域名在 `direct_whitelist.txt` 中，已从代理规则中移除，确保走直连。\n")
        log_lines.append("<details>")
        log_lines.append(f"<summary>展开查看被豁免的代理规则（{len(whitelist_removed_proxy)} 条）</summary>\n")
        log_lines.append("")
        for rule, kw, purpose in whitelist_removed_proxy:
            log_lines.append(f"- `{rule}`")
            log_lines.append(f"  - 匹配白名单：`{kw}`")
            log_lines.append(f"  - 用途：{purpose}")
        log_lines.append("")
        log_lines.append("</details>\n")

    if whitelist_removed_reject:
        log_lines.append(f"### 🛡️ 白名单豁免（去广告规则，共 {len(whitelist_removed_reject)} 条）\n")
        log_lines.append("**原因**：这些域名在 `direct_whitelist.txt` 中，已从去广告规则中移除，避免误拦截。\n")
        log_lines.append("<details>")
        log_lines.append(f"<summary>展开查看被豁免的去广告规则（{len(whitelist_removed_reject)} 条）</summary>\n")
        log_lines.append("")
        for rule, kw, purpose in whitelist_removed_reject:
            log_lines.append(f"- `{rule}`")
            log_lines.append(f"  - 匹配白名单：`{kw}`")
            log_lines.append(f"  - 用途：{purpose}")
        log_lines.append("")
        log_lines.append("</details>\n")

    force_proxy_rules = [f"DOMAIN,{d},PROXY" for d in FORCE_PROXY_DOMAINS]
    merged_proxy_rules = merge_unique(merged_proxy_rules, force_proxy_rules)

    valid_proxy, invalid_proxy, invalid_proxy_details = quality_check_rules(merged_proxy_rules, "代理规则")
    valid_reject, invalid_reject, invalid_reject_details = quality_check_rules(merged_reject_rules, "去广告规则")
    all_quality_issues.extend([(rule, reason) for rule, reason in invalid_proxy_details])
    all_quality_issues.extend([(rule, reason) for rule, reason in invalid_reject_details])

    valid_proxy, dedup_proxy = deduplicate_rules(valid_proxy, "代理规则")
    valid_reject, dedup_reject = deduplicate_rules(valid_reject, "去广告规则")

    proxy_conflicts = detect_rule_conflicts(valid_proxy)
    reject_conflicts = detect_rule_conflicts(valid_reject)
    proxy_parent_child = detect_parent_child_conflicts(valid_proxy)
    reject_parent_child = detect_parent_child_conflicts(valid_reject)
    all_conflicts.extend(proxy_conflicts)
    all_conflicts.extend(reject_conflicts)
    all_parent_child_conflicts.extend(proxy_parent_child)
    all_parent_child_conflicts.extend(reject_parent_child)

    added_proxy_rules = get_added_items(original_proxy_rules, valid_proxy)
    added_reject_rules = get_added_items(original_reject_rules, valid_reject)

    sorted_proxy_rules = sort_rules(valid_proxy)
    sorted_reject_rules = sort_rules(valid_reject)

    proxy_stats = {
        'original': len(original_proxy_rules),
        'added': len(added_proxy_rules),
        'deduped': len(dedup_proxy),
        'final': len(sorted_proxy_rules)
    }
    reject_stats = {
        'original': len(original_reject_rules),
        'added': len(added_reject_rules),
        'deduped': len(dedup_reject),
        'final': len(sorted_reject_rules)
    }

    if invalid_proxy_details:
        log_lines.append(f"### ❌ 代理规则质量检查异常（共 {len(invalid_proxy_details)} 条）\n")
        log_lines.append("**处理动作**：异常规则已从最终模块中移除。\n")
        log_lines.append("<details>")
        log_lines.append(f"<summary>展开查看异常规则及原因</summary>\n")
        log_lines.append("```")
        for rule, reason in invalid_proxy_details:
            log_lines.append(f"- {rule}  (原因: {reason})")
        log_lines.append("```")
        log_lines.append("</details>\n")

    if invalid_reject_details:
        log_lines.append(f"### ❌ 去广告规则质量检查异常（共 {len(invalid_reject_details)} 条）\n")
        log_lines.append("**处理动作**：异常规则已从最终模块中移除。\n")
        log_lines.append("<details>")
        log_lines.append(f"<summary>展开查看异常规则及原因</summary>\n")
        log_lines.append("```")
        for rule, reason in invalid_reject_details:
            log_lines.append(f"- {rule}  (原因: {reason})")
        log_lines.append("```")
        log_lines.append("</details>\n")

    append_dedup_log(log_lines, dedup_proxy, "代理规则")
    append_dedup_log(log_lines, dedup_reject, "去广告规则")

    if proxy_conflicts or reject_conflicts:
        total_conflicts = len(proxy_conflicts) + len(reject_conflicts)
        log_lines.append(f"### ⚠️ Shield 模块同域名策略冲突（共 {total_conflicts} 组）\n")
        log_lines.append("**判断依据**：同一域名出现多个规则，且策略不同。\n")
        log_lines.append("**处理动作**：排序后靠前的规则优先生效，后续冲突规则不会影响最终策略，但已记录。\n")
        log_lines.append("<details>")
        log_lines.append(f"<summary>展开查看冲突详情</summary>\n")
        for c in proxy_conflicts + reject_conflicts:
            log_lines.append(f"**{c['key']}**")
            log_lines.append("```")
            for r in c['rules']:
                log_lines.append(f"- {r}")
            log_lines.append("```")
        log_lines.append("</details>\n")

    if proxy_parent_child or reject_parent_child:
        total_parent_child = len(proxy_parent_child) + len(reject_parent_child)
        log_lines.append(f"### ⚠️ 父子域冲突（合计 {total_parent_child} 组）\n")
        log_lines.append("**判断依据**：DOMAIN 规则被 DOMAIN-SUFFIX 规则覆盖且策略不同。\n")
        log_lines.append("**处理动作**：排序后 DOMAIN 规则在前，将优先生效。\n")
        log_lines.append("<details>")
        log_lines.append(f"<summary>展开查看冲突详情</summary>\n")
        for c in proxy_parent_child + reject_parent_child:
            log_lines.append(f"- {c['description']}")
        log_lines.append("</details>\n")

    log_lines.append("### 上游源状态\n")
    log_lines.extend([f"- {status}" for status in proxy_source_status])
    log_lines.append(f"\n**原有代理规则数**: {len(original_proxy_rules)}")
    log_lines.append(f"**新增代理规则数**: {len(added_proxy_rules)}")
    log_lines.append(f"**更新后代理规则总数**: {len(sorted_proxy_rules)}\n")
    if added_proxy_rules:
        log_lines.append("#### 新增代理规则明细\n")
        log_lines.append("<details>")
        log_lines.append(f"<summary>展开查看新增代理规则（共 {len(added_proxy_rules)} 条）</summary>\n")
        log_lines.append("```")
        log_lines.extend(added_proxy_rules)
        log_lines.append("```")
        log_lines.append("</details>\n")

    log_lines.append("## 去广告模块\n")
    log_lines.append("### 上游源状态\n")
    log_lines.extend([f"- {status}" for status in shield_source_status])
    log_lines.append(f"\n**原有去广告规则数**: {len(original_reject_rules)}")
    log_lines.append(f"**新增去广告规则数**: {len(added_reject_rules)}")
    log_lines.append(f"**更新后去广告规则总数**: {len(sorted_reject_rules)}\n")
    if added_reject_rules:
        log_lines.append("#### 新增去广告规则明细\n")
        log_lines.append("<details>")
        log_lines.append(f"<summary>展开查看新增去广告规则（共 {len(added_reject_rules)} 条）</summary>\n")
        log_lines.append("```")
        log_lines.extend(added_reject_rules)
        log_lines.append("```")
        log_lines.append("</details>\n")

    original_hostname_list = []
    if original_hostnames:
        clean_original = original_hostnames.replace('%APPEND%', '').strip()
        if clean_original:
            original_hostname_list = [h.strip() for h in clean_original.split(',') if h.strip()]

    candidate_hostnames = original_hostname_list + [h for h in new_hostnames_set if h not in original_hostname_list]

    filtered_hostnames = []
    sensitive_removed = []
    dangerous_domains = []
    invalid_hostnames = []

    for h in candidate_hostnames:
        if not is_valid_mitm_hostname(h):
            invalid_hostnames.append(h)
            continue
        if h in blacklisted_hostnames:
            continue
        if is_sensitive_hostname(h):
            sensitive_removed.append(h)
            continue
        if is_dangerous_hostname(h):
            dangerous_domains.append(h)
        filtered_hostnames.append(h)

    update_flagged_domains_file(dangerous_domains)

    log_subdir = get_log_dir(current_date)
    snapshot_path = os.path.join(log_subdir, "dangerous_domains.txt")
    with open(snapshot_path, 'w', encoding='utf-8') as f:
        f.write(f"# 危险域名快照 {current_date}\n")
        f.write(f"# 共 {len(dangerous_domains)} 个\n\n")
        for d in sorted(dangerous_domains):
            f.write(d + "\n")

    merged_hostnames = ', '.join(filtered_hostnames)
    if FORCE_APPEND:
        if not merged_hostnames.startswith('%APPEND%'):
            merged_hostnames = '%APPEND% ' + merged_hostnames

    if sensitive_removed:
        log_lines.append("## ⚠️ 敏感域名已自动过滤（银行/支付）\n")
        log_lines.append("**原因**：域名包含银行/支付关键词，为防止隐私泄露，不加入解密列表。\n")
        log_lines.append("<details>")
        log_lines.append(f"<summary>展开查看被过滤的敏感域名（共 {len(sensitive_removed)} 个）</summary>\n")
        log_lines.append("```")
        log_lines.extend([h for h in sensitive_removed])
        log_lines.append("```")
        log_lines.append("</details>\n")

    if invalid_hostnames:
        log_lines.append("## 🧹 解密域名格式清理（瘦身 A）\n")
        log_lines.append("**原因**：这些不是合法域名格式（纯 IP、IPv6、星号位置不对、含问号等），解密匹配永远命中不了，已从解密列表移除。\n")
        log_lines.append("<details>")
        log_lines.append(f"<summary>展开查看被清理的解密域名（共 {len(invalid_hostnames)} 个）</summary>\n")
        log_lines.append("```")
        log_lines.extend([h for h in invalid_hostnames])
        log_lines.append("```")
        log_lines.append("</details>\n")

    new_dangerous = [d for d in dangerous_domains if d not in existing_flagged]
    if new_dangerous:
        log_lines.append(f"## ⚠️ 新发现危险域名（共 {len(new_dangerous)} 个，默认保留）\n")
        log_lines.append("**说明**：这些域名可能涉及广告/追踪，但未自动拉黑。如需拉黑，编辑 `config/flagged_domains.txt`，在对应域名后加 `#black`。\n")
        log_lines.append("<details>")
        log_lines.append(f"<summary>展开查看危险域名列表</summary>\n")
        log_lines.append("```")
        log_lines.extend([h for h in new_dangerous])
        log_lines.append("```")
        log_lines.append("</details>\n")

    # ===== JS 脚本本地化（折叠输出） =====
    download_log = []
    script_blacklist = set()
    updated_scripts = localize_scripts(merged_scripts, LOCAL_JS_DIR, download_log, script_blacklist)
    # 2026-11-30 瘦身 A（补）：本地化会把不同原始地址、内容相同的脚本指向同一个本地
    # 文件，输出行可能再次撞成一样的，这里再去重一次，保证写盘的脚本行行行不同。
    updated_scripts = list(dict.fromkeys(updated_scripts))
    if download_log:
        log_lines.append("## JS 脚本本地化\n")
        log_lines.append("<details>")
        log_lines.append(f"<summary>展开查看 JS 本地化详情（共 {len(download_log)} 条）</summary>\n")
        log_lines.append("```")
        log_lines.extend([f"- {status}" for status in download_log])
        log_lines.append("```")
        log_lines.append("</details>\n")

    shield_parts = [
        "#!name=NetPilot Shield",
        f"#!desc=代理规则: {len(sorted_proxy_rules)} ｜ 去广告规则: {len(sorted_reject_rules)}",
        "# 描述：代理分流 + 去广告模块，自动更新",
        f"# 更新时间: {current_time}",
        f"# 代理规则总数: {len(sorted_proxy_rules)}",
        f"# 去广告规则总数: {len(sorted_reject_rules)}",
        "[Rule]"
    ]
    shield_parts.append("# --- 代理分流规则 ---")
    shield_parts.append("\n".join(sorted_proxy_rules))
    shield_parts.append("# --- 去广告拦截规则 ---")
    shield_parts.append("\n".join(sorted_reject_rules))
    shield_parts.append("[URL Rewrite]")
    shield_parts.append("\n".join(merged_rewrites))
    shield_parts.append("[Script]")
    shield_parts.append("\n".join(updated_scripts))
    shield_parts.append("[MITM]")
    shield_parts.append(f"enable = true\nhostname = {merged_hostnames}")
    shield_content = "\n\n".join(shield_parts) + "\n"

    shield_health_ok, shield_health_msg = health_check_module(shield_content, "Shield模块", min_rules=50)
    health_checks.append(shield_health_msg)
    log_lines.append(f"🩺 {shield_health_msg}\n")

    if shield_health_ok:
        os.makedirs(os.path.dirname(SHIELD_MODULE_PATH), exist_ok=True)
        with open(SHIELD_MODULE_PATH, 'w', encoding='utf-8') as f:
            f.write(shield_content)
        log_lines.append(f"✅ Shield 模块已写入，代理 {len(sorted_proxy_rules)} 条，去广告 {len(sorted_reject_rules)} 条\n")
        print("Shield module written with merged content (proxy + adblock separated).")
    else:
        log_lines.append("⚠️ Shield 模块健康检查未通过，已保留原文件\n")

    # ===== Direct 影子规则清理（2026-11-30 瘦身 A）=====
    # Shield 模块排在 Direct 上面先命中：同一个（类型，域名）在 Shield 里已有不同
    # 策略时，Direct 里那条永远走不到，是死规则。这里用本轮最终的 Shield 规则集
    # 过滤 Direct，删掉后重写 Direct 文件，并同步更新计数（下游 DNS 检测、README
    # 与统计都用过滤后的数字）。两个模块都通过健康检查才动，免得用没落盘的规则集
    # 误删。
    shadow_removed = []
    if shield_health_ok and direct_health_ok and sorted_direct_rules and (sorted_proxy_rules or sorted_reject_rules):
        shield_policy = {}
        for _r in sorted_proxy_rules + sorted_reject_rules:
            _parts = _r.split(',')
            if len(_parts) >= 3:
                shield_policy[(_parts[0], _parts[1].strip().lower())] = _parts[-1].strip().upper()
        kept_direct = []
        for _rule in sorted_direct_rules:
            _p = _rule.split(',')
            if len(_p) >= 3:
                _key = (_p[0], _p[1].strip().lower())
                if _key in shield_policy and shield_policy[_key] != _p[-1].strip().upper():
                    shadow_removed.append(_rule)
                    continue
            kept_direct.append(_rule)
        if shadow_removed:
            sorted_direct_rules = sort_rules(kept_direct)
            direct_stats['final'] = len(sorted_direct_rules)
            direct_parts = [
                "#!name=NetPilot Direct",
                f"#!desc=直连规则总数: {len(sorted_direct_rules)}",
                "# 描述：国内直连规则，自动更新",
                f"# 更新时间: {current_time}",
                f"# 直连规则总数: {len(sorted_direct_rules)}",
                "[Rule]"
            ]
            direct_parts.append("\n".join(f"DOMAIN-SUFFIX,{d},PROXY" for d in FORCE_PROXY_DOMAINS))
            direct_parts.append("\n".join(sorted_direct_rules))
            direct_parts.append("GEOIP,CN,DIRECT")
            direct_module = "\n\n".join(direct_parts) + "\n"
            with open(DIRECT_MODULE_PATH, 'w', encoding='utf-8') as f:
                f.write(direct_module)
            log_lines.append(f"### 🧹 Direct 影子规则清理（共 {len(shadow_removed)} 条）\n")
            log_lines.append("**原因**：这些域名在 Shield 里已有不同策略的同类型规则，Shield 排在上面先命中，Direct 里这条永远走不到。\n")
            log_lines.append("<details>")
            log_lines.append(f"<summary>展开查看被清理的影子规则（{len(shadow_removed)} 条）</summary>\n")
            log_lines.append("```")
            log_lines.extend(shadow_removed)
            log_lines.append("```")
            log_lines.append("</details>\n")
            print(f"Removed {len(shadow_removed)} shadowed Direct rules.")

    independent_log = []
    for filename, url in UPSTREAM_JS_SOURCES.items():
        local_path = os.path.join(LOCAL_JS_DIR, filename)
        os.makedirs(LOCAL_JS_DIR, exist_ok=True)
        if SKIP_EXISTING_JS and os.path.exists(local_path):
            continue
        try:
            content = fetch(url)
            with open(local_path, 'w', encoding='utf-8') as f:
                f.write(content)
            independent_log.append(f"✅ {filename} 下载成功")
            risks = scan_js_content(content)
            if risks:
                independent_log.append(f"⚠️ {filename} 可疑模式: {', '.join(risks[:3])}")
            health_data = update_source_health(url, success=True, health_data=health_data)
        except Exception as e:
            independent_log.append(f"❌ {filename} 下载失败: {e}")
            health_data = update_source_health(url, success=False, error=e, health_data=health_data)

    if independent_log:
        log_lines.append("## 独立 JS 源\n")
        log_lines.append("<details>")
        log_lines.append(f"<summary>展开查看独立 JS 源详情（共 {len(independent_log)} 条）</summary>\n")
        log_lines.append("```")
        log_lines.extend([f"- {status}" for status in independent_log])
        log_lines.append("```")
        log_lines.append("</details>\n")

    render_health_summary(health_data, log_lines)

    dns_risks = detect_dns_leak_risks(
        direct_rules=sorted_direct_rules,
        proxy_rules=sorted_proxy_rules,
        main_config_path=MAIN_CONFIG_PATH
    )
    log_lines.append("## 🔒 DNS 泄漏风险检测\n")
    if dns_risks:
        high_risks = [r for r in dns_risks if r['severity'] == '高']
        medium_risks = [r for r in dns_risks if r['severity'] == '中']
        low_risks = [r for r in dns_risks if r['severity'] == '低']

        if high_risks:
            log_lines.append(f"### 🔴 高风险（{len(high_risks)} 条）\n")
            log_lines.append("<details>")
            log_lines.append(f"<summary>展开查看高风险详情</summary>\n")
            for risk in high_risks:
                log_lines.append(f"- **{risk['type']}**")
                log_lines.append(f"  {risk['description']}\n")
            log_lines.append("</details>\n")

        if medium_risks:
            log_lines.append(f"### 🟡 中风险（{len(medium_risks)} 条）\n")
            log_lines.append("<details>")
            log_lines.append(f"<summary>展开查看中风险详情</summary>\n")
            for risk in medium_risks:
                log_lines.append(f"- **{risk['type']}**")
                log_lines.append(f"  {risk['description']}\n")
            log_lines.append("</details>\n")

        if low_risks:
            log_lines.append(f"### 🟢 低风险（{len(low_risks)} 条）\n")
            log_lines.append("<details>")
            log_lines.append(f"<summary>展开查看低风险详情</summary>\n")
            for risk in low_risks:
                log_lines.append(f"- **{risk['type']}**")
                log_lines.append(f"  {risk['description']}\n")
            log_lines.append("</details>\n")

        log_lines.append("\n")
    else:
        log_lines.append("未发现明显的 DNS 泄漏风险。\n\n")

    log_lines.append("---\n")
    log_content = "\n".join(log_lines)
    log_file_path = get_log_file_path(current_date)
    with open(log_file_path, 'w', encoding='utf-8') as f:
        f.write(log_content)
    print(f"Log written to {log_file_path}")

    save_source_health(health_data)

    today_stats["added_direct"] += len(added_direct_rules)
    today_stats["added_proxy"] += len(added_proxy_rules)
    today_stats["added_reject"] += len(added_reject_rules)
    save_today_stats(current_date, today_stats)

    update_readme(
        direct_total=len(sorted_direct_rules),
        proxy_total=len(sorted_proxy_rules),
        reject_total=len(sorted_reject_rules),
        added_direct=today_stats["added_direct"],
        added_proxy=today_stats["added_proxy"],
        added_reject=today_stats["added_reject"],
        current_date=current_date,
    )

    generate_change_report(
        current_date=current_date,
        log_lines=log_lines,
        direct_stats=direct_stats,
        proxy_stats=proxy_stats,
        reject_stats=reject_stats,
        conflicts=all_conflicts,
        parent_child_conflicts=all_parent_child_conflicts,
        quality_issues=all_quality_issues,
        health_data=health_data,
        dns_risks=dns_risks,
    )

    return 0

if __name__ == "__main__":
    sys.exit(main())