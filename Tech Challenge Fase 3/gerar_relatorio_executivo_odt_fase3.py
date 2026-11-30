"""
Script: gerar_relatorio_executivo_odt_fase2.py
Objetivo: Gerar relatorio_executivo_fase3.odt a partir de relatorio_executivo_fase3.md,
utilizando RIGOROSAMENTE as mesmas configurações de layout, estilos, tipografia,
cabeçalho oficial da FIAP e rodapé existentes em relatorio_executivo_TechChallenge_1.odt.

Aprimoramento Visual:
Substitui integralmente todos os blocos "plain text" / ASCII art e diagramas Mermaid
pelas imagens gráficas de altíssima definição (.png) existentes na subpasta assets/,
garantindo uma experiência visual executiva de padrão internacional no documento final.
"""

import os
import sys
import re
import zipfile
import xml.etree.ElementTree as ET
from PIL import Image

# Configuração de encoding UTF-8
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MD_PATH = os.path.join(BASE_DIR, "relatorio_executivo_fase3.md")
TEMPLATE_ODT_PATH = os.path.join(os.path.dirname(BASE_DIR), "Tech Challenge Fase 2", "Entrega Fase 1", "relatorio_executivo_TechChallenge_1.odt")
ASSETS_DIR = os.path.join(BASE_DIR, "assets")
OUTPUT_ODT_PATH = os.path.join(BASE_DIR, "relatorio_executivo_fase3.odt")

print(f"Lendo Markdown: {MD_PATH}")
print(f"Usando Template ODT: {TEMPLATE_ODT_PATH}")
print(f"Diretório de Assets: {ASSETS_DIR}")
print(f"Destino ODT: {OUTPUT_ODT_PATH}")

NAMESPACES = {
    'office': 'urn:oasis:names:tc:opendocument:xmlns:office:1.0',
    'style': 'urn:oasis:names:tc:opendocument:xmlns:style:1.0',
    'text': 'urn:oasis:names:tc:opendocument:xmlns:text:1.0',
    'table': 'urn:oasis:names:tc:opendocument:xmlns:table:1.0',
    'draw': 'urn:oasis:names:tc:opendocument:xmlns:drawing:1.0',
    'fo': 'urn:oasis:names:tc:opendocument:xmlns:xsl-fo-compatible:1.0',
    'svg': 'urn:oasis:names:tc:opendocument:xmlns:svg-compatible:1.0',
    'xlink': 'http://www.w3.org/1999/xlink',
    'meta': 'urn:oasis:names:tc:opendocument:xmlns:meta:1.0',
    'loext': 'urn:org:documentfoundation:names:experimental:office:xmlns:loext:1.0',
    'manifest': 'urn:oasis:names:tc:opendocument:xmlns:manifest:1.0',
}

for prefix, uri in NAMESPACES.items():
    ET.register_namespace(prefix, uri)

def qname(ns, tag):
    return f"{{{NAMESPACES[ns]}}}{tag}"

def ensure_times_font(root):
    font_decls = root.find('office:font-face-decls', NAMESPACES)
    if font_decls is None:
        font_decls = ET.SubElement(root, qname('office', 'font-face-decls'))
    has_times = False
    for ff in font_decls.findall('style:font-face', NAMESPACES):
        if ff.attrib.get(qname('style', 'name')) == 'Times New Roman':
            has_times = True
            break
    if not has_times:
        new_ff = ET.SubElement(font_decls, qname('style', 'font-face'))
        new_ff.set(qname('style', 'name'), 'Times New Roman')
        new_ff.set(qname('svg', 'font-family'), "'Times New Roman'")
        new_ff.set(qname('style', 'font-family-generic'), 'roman')
        new_ff.set(qname('style', 'font-pitch'), 'variable')

# ==============================================================================
# 1. ATUALIZAÇÃO DE STYLES.XML (Cabeçalho da Fase 2 e Integrantes)
# ==============================================================================
def update_styles_xml(styles_xml_str):
    root = ET.fromstring(styles_xml_str)
    ensure_times_font(root)
    
    header = root.find('.//style:header', NAMESPACES)
    if header is not None:
        for p in header.findall('.//text:p', NAMESPACES):
            text = ''.join(p.itertext())
            if 'Fase 1' in text:
                for child in list(p):
                    p.remove(child)
                ET.SubElement(p, qname('text', 'tab'))
                ET.SubElement(p, qname('text', 'tab'))
                ET.SubElement(p, qname('text', 'tab'))
                ET.SubElement(p, qname('text', 'tab'))
                p.text = ""
                span = ET.SubElement(p, qname('text', 'span'))
                span.text = "Tech Challenge – Fase 3"
        
        integrantes = [
            "Alessandro Dos Santos - RM376092",
            "André Palermo - RM374038",
            "Michel Lages Balbuena - RM375667"
        ]
        
        cell = header.find('.//table:table-cell', NAMESPACES)
        if cell is not None:
            mp3_paras = [p for p in cell.findall('text:p', NAMESPACES) if p.attrib.get(qname('text', 'style-name')) == 'MP3']
            for p in mp3_paras:
                cell.remove(p)
            
            for nome in integrantes:
                new_p = ET.SubElement(cell, qname('text', 'p'))
                new_p.set(qname('text', 'style-name'), 'MP3')
                new_p.text = nome

        # Suprimir a linha em branco residual removendo a altura mínima fixa da linha da tabela de cabeçalho
        t41 = root.find(".//style:style[@style:name='Tabela4.1']", NAMESPACES)
        if t41 is not None:
            row_props = t41.find('style:table-row-properties', NAMESPACES)
            if row_props is not None:
                min_h_key = qname('style', 'min-row-height')
                if min_h_key in row_props.attrib:
                    del row_props.attrib[min_h_key]

    return ET.tostring(root, encoding='utf-8', xml_declaration=True)

# ==============================================================================
# 2. PARSER DE INLINE MARKDOWN PARA SPANS ODF
# ==============================================================================
def parse_inlines_to_odf(parent_elem, text):
    if not text:
        return

    pattern = re.compile(
        r'(\[(?P<link_text>[^\]]+)\]\((?P<link_url>[^\)]+)\))|'
        r'(\*\*\*(?P<bold_italic>[^\*]+)\*\*\*)|'
        r'(\*\*(?P<bold>[^\*]+)\*\*)|'
        r'(\*(?P<italic>[^\*]+)\*)|'
        r'(`(?P<code>[^`]+)`)'
    )
    
    pos = 0
    for match in pattern.finditer(text):
        start, end = match.span()
        if start > pos:
            _append_text_chunk(parent_elem, text[pos:start])
        
        if match.group('link_text'):
            a = ET.SubElement(parent_elem, qname('text', 'a'))
            a.set(qname('xlink', 'type'), 'simple')
            a.set(qname('xlink', 'href'), match.group('link_url'))
            span = ET.SubElement(a, qname('text', 'span'))
            span.set(qname('text', 'style-name'), 'T_Link')
            span.text = match.group('link_text')
        elif match.group('bold_italic'):
            span = ET.SubElement(parent_elem, qname('text', 'span'))
            span.set(qname('text', 'style-name'), 'T_BoldItalic')
            span.text = match.group('bold_italic')
        elif match.group('bold'):
            span = ET.SubElement(parent_elem, qname('text', 'span'))
            span.set(qname('text', 'style-name'), 'T_Bold')
            span.text = match.group('bold')
        elif match.group('italic'):
            span = ET.SubElement(parent_elem, qname('text', 'span'))
            span.set(qname('text', 'style-name'), 'T_Italic')
            span.text = match.group('italic')
        elif match.group('code'):
            span = ET.SubElement(parent_elem, qname('text', 'span'))
            span.set(qname('text', 'style-name'), 'T_InlineCode')
            span.text = match.group('code')
        
        pos = end
    
    if pos < len(text):
        _append_text_chunk(parent_elem, text[pos:])

def _append_text_chunk(parent_elem, chunk):
    if not chunk:
        return
    if len(parent_elem) == 0:
        parent_elem.text = (parent_elem.text or '') + chunk
    else:
        parent_elem[-1].tail = (parent_elem[-1].tail or '') + chunk

# ==============================================================================
# 3. CONVERSOR DE BLOCO PARA IMAGEM OU CÓDIGO
# ==============================================================================
def insert_image_frame(body_text, img_file, image_catalog, figure_num):
    """Insere um frame ODF perfeitamente centralizado com a imagem e legenda."""
    if img_file not in image_catalog:
        return figure_num

    info = image_catalog[img_file]
    
    img_p = ET.SubElement(body_text, qname('text', 'p'))
    img_p.set(qname('text', 'style-name'), 'P_ImagePara')
    
    frame = ET.SubElement(img_p, qname('draw', 'frame'))
    frame.set(qname('draw', 'style-name'), 'fr1')
    frame.set(qname('draw', 'name'), f'Figura_{figure_num}')
    frame.set(qname('text', 'anchor-type'), 'as-char')
    frame.set(qname('svg', 'width'), f"{info['display_w']:.2f}cm")
    frame.set(qname('svg', 'height'), f"{info['display_h']:.2f}cm")
    frame.set(qname('draw', 'z-index'), '0')
    
    draw_img = ET.SubElement(frame, qname('draw', 'image'))
    draw_img.set(qname('xlink', 'href'), f"Pictures/{img_file}")
    draw_img.set(qname('xlink', 'type'), 'simple')
    draw_img.set(qname('xlink', 'show'), 'embed')
    draw_img.set(qname('xlink', 'actuate'), 'onLoad')
    draw_img.set(qname('draw', 'mime-type'), 'image/png')
    
    cap_p = ET.SubElement(body_text, qname('text', 'p'))
    cap_p.set(qname('text', 'style-name'), 'P_Caption')
    cap_span = ET.SubElement(cap_p, qname('text', 'span'))
    cap_span.text = f"Figura {figure_num} — {info['caption']}"
    
    return figure_num + 1

# ==============================================================================
# 4. CONSTRUTOR DE CONTENT.XML
# ==============================================================================
def create_content_xml(template_content_xml_str, md_content, image_catalog):
    root = ET.fromstring(template_content_xml_str)
    ensure_times_font(root)
    
    auto_styles = root.find('office:automatic-styles', NAMESPACES)
    if auto_styles is None:
        auto_styles = ET.SubElement(root, qname('office', 'automatic-styles'))
    
    custom_styles = [
        ('P_Title', 'paragraph', 'Heading_20_1', [
            ('style:paragraph-properties', {'fo:margin-top': '0.5cm', 'fo:margin-bottom': '0.3cm', 'fo:line-height': '115%', 'fo:keep-with-next': 'always'}),
            ('style:text-properties', {'fo:font-size': '20pt', 'fo:font-weight': 'bold', 'fo:color': '#1f497d', 'style:font-name': 'Times New Roman'})
        ]),
        ('P_H2_PageBreak', 'paragraph', 'Heading_20_2', [
            ('style:paragraph-properties', {'fo:break-before': 'page', 'fo:margin-top': '0.6cm', 'fo:margin-bottom': '0.35cm', 'fo:line-height': '115%', 'fo:keep-with-next': 'always'}),
            ('style:text-properties', {'fo:font-size': '15.5pt', 'fo:font-weight': 'bold', 'fo:color': '#365f91', 'style:font-name': 'Times New Roman'})
        ]),
        ('P_H2_NoBreak', 'paragraph', 'Heading_20_2', [
            ('style:paragraph-properties', {'fo:margin-top': '0.4cm', 'fo:margin-bottom': '0.25cm', 'fo:line-height': '115%', 'fo:keep-with-next': 'always'}),
            ('style:text-properties', {'fo:font-size': '14pt', 'fo:font-weight': 'bold', 'fo:color': '#365f91', 'style:font-name': 'Times New Roman'})
        ]),
        ('P_H3', 'paragraph', 'Heading_20_3', [
            ('style:paragraph-properties', {'fo:margin-top': '0.45cm', 'fo:margin-bottom': '0.2cm', 'fo:line-height': '115%', 'fo:keep-with-next': 'always'}),
            ('style:text-properties', {'fo:font-size': '12.5pt', 'fo:font-weight': 'bold', 'fo:color': '#4f81bd', 'style:font-name': 'Times New Roman'})
        ]),
        ('P_H4', 'paragraph', 'Heading_20_4', [
            ('style:paragraph-properties', {'fo:margin-top': '0.35cm', 'fo:margin-bottom': '0.15cm', 'fo:line-height': '115%', 'fo:keep-with-next': 'always'}),
            ('style:text-properties', {'fo:font-size': '11.5pt', 'fo:font-weight': 'bold', 'fo:font-style': 'italic', 'fo:color': '#244062', 'style:font-name': 'Times New Roman'})
        ]),
        ('P_Normal', 'paragraph', 'normal', [
            ('style:paragraph-properties', {'fo:margin-top': '0cm', 'fo:margin-bottom': '0.25cm', 'fo:line-height': '115%', 'fo:text-align': 'justify', 'fo:hyphenate': 'true'}),
            ('style:text-properties', {'fo:font-size': '11pt', 'fo:color': '#111827', 'style:font-name': 'Times New Roman'})
        ]),
        ('P_ListItem', 'paragraph', 'normal', [
            ('style:paragraph-properties', {'fo:margin-top': '0.05cm', 'fo:margin-bottom': '0.12cm', 'fo:line-height': '115%', 'fo:text-align': 'justify', 'fo:hyphenate': 'true'}),
            ('style:text-properties', {'fo:font-size': '11pt', 'fo:color': '#111827', 'style:font-name': 'Times New Roman'})
        ]),
        ('P_TableCell', 'paragraph', 'normal', [
            ('style:paragraph-properties', {'fo:margin-top': '0cm', 'fo:margin-bottom': '0cm', 'fo:line-height': '110%', 'fo:text-align': 'left'}),
            ('style:text-properties', {'fo:font-size': '9.5pt', 'fo:color': '#111827', 'style:font-name': 'Calibri'})
        ]),
        ('P_CodeBlock', 'paragraph', 'normal', [
            ('style:paragraph-properties', {
                'fo:margin-top': '0.2cm', 'fo:margin-bottom': '0.25cm', 'fo:line-height': '110%',
                'fo:background-color': '#f8fafc', 'fo:padding-left': '0.35cm', 'fo:padding-right': '0.35cm',
                'fo:padding-top': '0.25cm', 'fo:padding-bottom': '0.25cm',
                'fo:border-left': '0.08cm solid #4f81bd', 'fo:border-right': '0.02cm solid #e2e8f0',
                'fo:border-top': '0.02cm solid #e2e8f0', 'fo:border-bottom': '0.02cm solid #e2e8f0'
            }),
            ('style:text-properties', {'fo:font-size': '9pt', 'fo:color': '#1e293b', 'style:font-name': 'Consolas'})
        ]),
        ('P_Callout', 'paragraph', 'normal', [
            ('style:paragraph-properties', {
                'fo:margin-top': '0.25cm', 'fo:margin-bottom': '0.25cm', 'fo:line-height': '115%', 'fo:text-align': 'justify',
                'fo:background-color': '#fdf2f4', 'fo:padding-left': '0.4cm', 'fo:padding-right': '0.3cm',
                'fo:padding-top': '0.2cm', 'fo:padding-bottom': '0.2cm',
                'fo:border-left': '0.1cm solid #a3284d'
            }),
            ('style:text-properties', {'fo:font-size': '10.5pt', 'fo:font-style': 'italic', 'fo:color': '#4c0519', 'style:font-name': 'Times New Roman'})
        ]),
        ('P_ImagePara', 'paragraph', 'normal', [
            ('style:paragraph-properties', {'fo:margin-top': '0.35cm', 'fo:margin-bottom': '0.1cm', 'fo:text-align': 'center', 'fo:keep-with-next': 'always'}),
            ('style:text-properties', {})
        ]),
        ('P_Caption', 'paragraph', 'normal', [
            ('style:paragraph-properties', {'fo:margin-top': '0.1cm', 'fo:margin-bottom': '0.45cm', 'fo:text-align': 'center'}),
            ('style:text-properties', {'fo:font-size': '9.5pt', 'fo:font-style': 'italic', 'fo:color': '#64748b', 'style:font-name': 'Times New Roman'})
        ]),
        ('T_Bold', 'text', None, [
            ('style:text-properties', {'fo:font-weight': 'bold'})
        ]),
        ('T_Italic', 'text', None, [
            ('style:text-properties', {'fo:font-style': 'italic'})
        ]),
        ('T_BoldItalic', 'text', None, [
            ('style:text-properties', {'fo:font-weight': 'bold', 'fo:font-style': 'italic'})
        ]),
        ('T_InlineCode', 'text', None, [
            ('style:text-properties', {'style:font-name': 'Consolas', 'fo:font-size': '9.5pt', 'fo:background-color': '#f1f5f9', 'fo:color': '#0f172a'})
        ]),
        ('T_Link', 'text', None, [
            ('style:text-properties', {'fo:color': '#2563eb', 'style:text-underline-style': 'solid'})
        ]),
        ('T_HeaderCell', 'text', None, [
            ('style:text-properties', {'fo:font-weight': 'bold', 'fo:font-size': '9.5pt', 'fo:color': '#ffffff', 'style:font-name': 'Calibri'})
        ]),
        ('Cell_Hdr', 'table-cell', None, [
            ('style:table-cell-properties', {
                'fo:background-color': '#244062',
                'fo:padding-left': '0.2cm', 'fo:padding-right': '0.2cm', 'fo:padding-top': '0.15cm', 'fo:padding-bottom': '0.15cm',
                'fo:border': '0.02cm solid #1d334e'
            })
        ]),
        ('Cell_Even', 'table-cell', None, [
            ('style:table-cell-properties', {
                'fo:background-color': '#ffffff',
                'fo:padding-left': '0.2cm', 'fo:padding-right': '0.2cm', 'fo:padding-top': '0.12cm', 'fo:padding-bottom': '0.12cm',
                'fo:border': '0.015cm solid #e2e8f0'
            })
        ]),
        ('Cell_Odd', 'table-cell', None, [
            ('style:table-cell-properties', {
                'fo:background-color': '#f8fafc',
                'fo:padding-left': '0.2cm', 'fo:padding-right': '0.2cm', 'fo:padding-top': '0.12cm', 'fo:padding-bottom': '0.12cm',
                'fo:border': '0.015cm solid #e2e8f0'
            })
        ]),
        ('Tbl_Standard', 'table', None, [
            ('style:table-properties', {
                'table:align': 'center', 'style:width': '17.19cm',
                'fo:margin-top': '0.25cm', 'fo:margin-bottom': '0.35cm'
            })
        ]),
    ]
    
    for s_name, family, parent, prop_list in custom_styles:
        existing = auto_styles.find(f"style:style[@style:name='{s_name}']", NAMESPACES)
        if existing is not None:
            auto_styles.remove(existing)
        
        st = ET.SubElement(auto_styles, qname('style', 'style'))
        st.set(qname('style', 'name'), s_name)
        st.set(qname('style', 'family'), family)
        if parent:
            st.set(qname('style', 'parent-style-name'), parent)
        
        for p_tag, p_attrs in prop_list:
            prefix, tag = p_tag.split(':')
            pelem = ET.SubElement(st, qname(prefix, tag))
            for k, v in p_attrs.items():
                k_prefix, k_tag = k.split(':')
                pelem.set(qname(k_prefix, k_tag), v)

    body_text = root.find('.//office:body/office:text', NAMESPACES)
    for child in list(body_text):
        if child.tag != qname('text', 'sequence-decls'):
            body_text.remove(child)
    
    lines = md_content.splitlines()
    i = 0
    total_lines = len(lines)
    
    table_counter = 0
    figure_counter = 1
    hr_counter = 0

    # Conjunto para controlar imagens já inseridas no fluxo para evitar repetição
    inserted_images = set()

    while i < total_lines:
        line = lines[i]
        stripped = line.strip()
        
        if not stripped:
            i += 1
            continue
        
        # Divisória Horizontal (---)
        if stripped == '---':
            hr_counter += 1
            hr_p = ET.SubElement(body_text, qname('text', 'p'))
            hr_p.set(qname('text', 'style-name'), 'normal')
            rect = ET.SubElement(hr_p, qname('draw', 'rect'))
            rect.set(qname('text', 'anchor-type'), 'as-char')
            rect.set(qname('style', 'rel-width'), '100%')
            rect.set(qname('draw', 'name'), f'Divisor_{hr_counter}')
            rect.set(qname('draw', 'style-name'), 'gr1')
            rect.set(qname('svg', 'width'), '17.192cm')
            rect.set(qname('svg', 'height'), '0.04cm')
            ET.SubElement(rect, qname('text', 'p'))
            i += 1
            continue
        
        # ======================================================================
        # DETECÇÃO E SUBSTITUIÇÃO DE BLOCOS DE CÓDIGO / PLAIN TEXT
        # ======================================================================
        if stripped.startswith('```'):
            code_lines = []
            lang = stripped[3:].strip().lower()
            i += 1
            while i < total_lines and not lines[i].strip().startswith('```'):
                code_lines.append(lines[i])
                i += 1
            i += 1 # consome o fechamento de ```
            
            joined_code = "\n".join(code_lines)
            
            # 1. Arco Evolutivo das 5 Fases
            if "[FASE 1: CONCLUÍDA]" in joined_code:
                img_file = "arco_evolutivo_5fases.png"
                figure_counter = insert_image_frame(body_text, img_file, image_catalog, figure_counter)
                inserted_images.add(img_file)
                continue
            
            # 2. Matriz Impacto x Viabilidade com 3ª Dimensão de Risco
            if "Impacto no Negócio" in joined_code and "Viabilidade Técnica" in joined_code:
                img_file = "matriz_impacto_viabilidade_risco.png"
                figure_counter = insert_image_frame(body_text, img_file, image_catalog, figure_counter)
                inserted_images.add(img_file)
                # Se a próxima linha contiver o aviso de imagem em HD, pula para não duplicar
                if i < total_lines and "matriz_impacto_viabilidade_risco.png" in lines[i]:
                    i += 1
                continue
            
            # 3. Matriz EPOCH
            if "Grau de Ambiguidade e Julgamento Cognitivo" in joined_code:
                img_file = "matriz_epoch_diagnostico.png"
                figure_counter = insert_image_frame(body_text, img_file, image_catalog, figure_counter)
                inserted_images.add(img_file)
                if i < total_lines and "matriz_epoch_diagnostico.png" in lines[i]:
                    i += 1
                continue
            
            # 4. Roadmap Executivo Agora / Em seguida / Mais tarde
            if 'HORIZONTE "AGORA"' in joined_code or 'HORIZONTE \\"AGORA\\"' in joined_code:
                img_file = "roadmap_agora_em_seguida_mais_tarde.png"
                figure_counter = insert_image_frame(body_text, img_file, image_catalog, figure_counter)
                inserted_images.add(img_file)
                if i < total_lines and "roadmap_agora_em_seguida_mais_tarde.png" in lines[i]:
                    i += 1
                continue
            
            # 5. Matriz de Riscos de Governança NIST
            if "Severidade do Impacto" in joined_code and "Probabilidade de Ocorrência" in joined_code:
                img_file = "matriz_riscos_governanca.png"
                figure_counter = insert_image_frame(body_text, img_file, image_catalog, figure_counter)
                inserted_images.add(img_file)
                if i < total_lines and "matriz_riscos_governanca.png" in lines[i]:
                    i += 1
                continue
            
            # 6. Mermaid: Loop Cognitivo BDI
            if lang == "mermaid" and "subgraph COGNICAO" in joined_code:
                img_file = "diagrama_loop_cognitivo_bdi.png"
                figure_counter = insert_image_frame(body_text, img_file, image_catalog, figure_counter)
                inserted_images.add(img_file)
                continue
            
            # 7. Mermaid: Topologia Multiagente Hierárquica
            if lang == "mermaid" and "Topologia Hierárquica" in md_content[max(0, md_content.find(joined_code)-300):md_content.find(joined_code)+len(joined_code)]:
                img_file = "diagrama_topologia_multiagente.png"
                figure_counter = insert_image_frame(body_text, img_file, image_catalog, figure_counter)
                inserted_images.add(img_file)
                continue
            
            # 8. Mermaid: Storyboard Jornada 1
            if lang == "mermaid" and "sequenceDiagram" in joined_code and "Review & CX" in joined_code:
                img_file = "storyboard_jornada_agente1.png"
                figure_counter = insert_image_frame(body_text, img_file, image_catalog, figure_counter)
                inserted_images.add(img_file)
                continue
            
            # 9. Mermaid: Storyboard Jornada 2
            if lang == "mermaid" and "SLA em Risco" in joined_code and "shipping_limit_date" in joined_code:
                img_file = "storyboard_jornada_agente2.png"
                figure_counter = insert_image_frame(body_text, img_file, image_catalog, figure_counter)
                inserted_images.add(img_file)
                continue
            
            # 10. Mermaid: Storyboard Jornada 3
            if lang == "mermaid" and "Hibernando" in joined_code and "Base Vetorial RAG" in joined_code:
                img_file = "storyboard_jornada_agente3.png"
                figure_counter = insert_image_frame(body_text, img_file, image_catalog, figure_counter)
                inserted_images.add(img_file)
                continue
            
            # Demais blocos de código (JSON Schemas, System Prompts): mantidos como código estruturado
            code_p = ET.SubElement(body_text, qname('text', 'p'))
            code_p.set(qname('text', 'style-name'), 'P_CodeBlock')
            for c_idx, cl in enumerate(code_lines):
                if c_idx > 0:
                    ET.SubElement(code_p, qname('text', 'line-break'))
                if len(code_p) == 0:
                    code_p.text = (code_p.text or '') + cl
                else:
                    code_p[-1].tail = (code_p[-1].tail or '') + cl
            continue

        # Citações / Callouts (> ...)
        if stripped.startswith('>'):
            callout_text = stripped.lstrip('>').strip()
            while i + 1 < total_lines and lines[i+1].strip().startswith('>'):
                i += 1
                callout_text += " " + lines[i].strip().lstrip('>').strip()
            
            call_p = ET.SubElement(body_text, qname('text', 'p'))
            call_p.set(qname('text', 'style-name'), 'P_Callout')
            parse_inlines_to_odf(call_p, callout_text)
            i += 1
            continue

        # Título H1 (# ...)
        if stripped.startswith('# '):
            title_text = stripped[2:].strip()
            p = ET.SubElement(body_text, qname('text', 'p'))
            p.set(qname('text', 'style-name'), 'P_Title')
            parse_inlines_to_odf(p, title_text)
            i += 1
            continue

        # Título H2 (## ...)
        if stripped.startswith('## '):
            h2_text = stripped[3:].strip()
            p = ET.SubElement(body_text, qname('text', 'p'))
            if re.match(r'^\d+\.', h2_text):
                p.set(qname('text', 'style-name'), 'P_H2_PageBreak')
            else:
                p.set(qname('text', 'style-name'), 'P_H2_NoBreak')
            parse_inlines_to_odf(p, h2_text)
            i += 1
            continue

        # Título H3 (### ...)
        if stripped.startswith('### '):
            h3_text = stripped[4:].strip()
            p = ET.SubElement(body_text, qname('text', 'p'))
            p.set(qname('text', 'style-name'), 'P_H3')
            parse_inlines_to_odf(p, h3_text)
            i += 1
            continue

        # Título H4 (#### ...)
        if stripped.startswith('#### '):
            h4_text = stripped[5:].strip()
            p = ET.SubElement(body_text, qname('text', 'p'))
            p.set(qname('text', 'style-name'), 'P_H4')
            parse_inlines_to_odf(p, h4_text)
            i += 1
            continue

        # Tabelas Markdown (| ... |)
        if stripped.startswith('|') and stripped.endswith('|'):
            table_lines = []
            while i < total_lines and lines[i].strip().startswith('|') and lines[i].strip().endswith('|'):
                table_lines.append(lines[i].strip())
                i += 1
            
            _build_odf_table(body_text, auto_styles, table_lines, table_counter)
            table_counter += 1
            continue

        # Listas com Bullets (* ... ou - ...)
        if stripped.startswith('* ') or stripped.startswith('- '):
            bullet_list = ET.SubElement(body_text, qname('text', 'list'))
            bullet_list.set(qname('text', 'style-name'), 'WWNum11')
            while i < total_lines and (lines[i].strip().startswith('* ') or lines[i].strip().startswith('- ')):
                item_text = lines[i].strip()[2:].strip()
                item = ET.SubElement(bullet_list, qname('text', 'list-item'))
                item_p = ET.SubElement(item, qname('text', 'p'))
                item_p.set(qname('text', 'style-name'), 'P_ListItem')
                parse_inlines_to_odf(item_p, item_text)
                i += 1
            continue

        # Listas Numeradas (1. ... ou 2. ...)
        if re.match(r'^\d+\.\s+', stripped):
            num_list = ET.SubElement(body_text, qname('text', 'list'))
            num_list.set(qname('text', 'style-name'), 'WWNum1')
            while i < total_lines and re.match(r'^\d+\.\s+', lines[i].strip()):
                item_text = re.sub(r'^\d+\.\s+', '', lines[i].strip()).strip()
                item = ET.SubElement(num_list, qname('text', 'list-item'))
                item_p = ET.SubElement(item, qname('text', 'p'))
                item_p.set(qname('text', 'style-name'), 'P_ListItem')
                parse_inlines_to_odf(item_p, item_text)
                i += 1
            continue

        # Chamadas de Imagens de Assets que não vieram de bloco de código
        # Ex: *(Visualização gráfica completa gerada em alta definição disponível em: assets/curva_tco_12meses.png)*
        img_match = re.search(r'assets/(?P<img_file>[^/)"\'\*]+\.png)', stripped)
        if img_match:
            img_file = img_match.group('img_file')
            # Se a imagem ainda não foi inserida na seção correspondente, insere agora
            if img_file in image_catalog and img_file not in inserted_images:
                figure_counter = insert_image_frame(body_text, img_file, image_catalog, figure_counter)
                inserted_images.add(img_file)
            i += 1
            continue

        # Parágrafo Padrão de Texto
        p = ET.SubElement(body_text, qname('text', 'p'))
        p.set(qname('text', 'style-name'), 'P_Normal')
        parse_inlines_to_odf(p, stripped)
        i += 1

    return ET.tostring(root, encoding='utf-8', xml_declaration=True)

# ==============================================================================
# 5. CONSTRUTOR DE TABELAS ODF
# ==============================================================================
def _build_odf_table(body_text, auto_styles, table_lines, table_idx):
    if len(table_lines) < 2:
        return
    
    header_raw = [c.strip() for c in table_lines[0].strip('|').split('|')]
    data_rows_raw = []
    for l in table_lines[2:]:
        cols = [c.strip() for c in l.strip('|').split('|')]
        data_rows_raw.append(cols)
    
    num_cols = len(header_raw)
    tbl_name = f"TabelaExec_{table_idx + 1}"
    
    table = ET.SubElement(body_text, qname('table', 'table'))
    table.set(qname('table', 'name'), tbl_name)
    table.set(qname('table', 'style-name'), 'Tbl_Standard')
    
    col_width = 17.19 / num_cols
    col_style_name = f"{tbl_name}.Col"
    
    col_st = ET.SubElement(auto_styles, qname('style', 'style'))
    col_st.set(qname('style', 'name'), col_style_name)
    col_st.set(qname('style', 'family'), 'table-column')
    col_props = ET.SubElement(col_st, qname('style', 'table-column-properties'))
    col_props.set(qname('style', 'column-width'), f"{col_width:.3f}cm")
    
    for _ in range(num_cols):
        col = ET.SubElement(table, qname('table', 'table-column'))
        col.set(qname('table', 'style-name'), col_style_name)
    
    header_rows = ET.SubElement(table, qname('table', 'table-header-rows'))
    hdr_row = ET.SubElement(header_rows, qname('table', 'table-row'))
    for c_text in header_raw:
        cell = ET.SubElement(hdr_row, qname('table', 'table-cell'))
        cell.set(qname('table', 'style-name'), 'Cell_Hdr')
        cell.set(qname('office', 'value-type'), 'string')
        cell_p = ET.SubElement(cell, qname('text', 'p'))
        cell_p.set(qname('text', 'style-name'), 'P_TableCell')
        span = ET.SubElement(cell_p, qname('text', 'span'))
        span.set(qname('text', 'style-name'), 'T_HeaderCell')
        span.text = c_text
        
    for r_idx, row_cols in enumerate(data_rows_raw):
        row = ET.SubElement(table, qname('table', 'table-row'))
        cell_style = 'Cell_Even' if r_idx % 2 == 0 else 'Cell_Odd'
        for c_idx in range(num_cols):
            val = row_cols[c_idx] if c_idx < len(row_cols) else ""
            cell = ET.SubElement(row, qname('table', 'table-cell'))
            cell.set(qname('table', 'style-name'), cell_style)
            cell.set(qname('office', 'value-type'), 'string')
            cell_p = ET.SubElement(cell, qname('text', 'p'))
            cell_p.set(qname('text', 'style-name'), 'P_TableCell')
            parse_inlines_to_odf(cell_p, val)

# ==============================================================================
# 6. ATUALIZAÇÃO DO MANIFEST.XML
# ==============================================================================
def update_manifest_xml(manifest_xml_str, image_catalog):
    root = ET.fromstring(manifest_xml_str)
    existing_paths = {entry.attrib.get(qname('manifest', 'full-path')) for entry in root.findall('manifest:file-entry', NAMESPACES)}
    
    for img_name in image_catalog.keys():
        full_path = f"Pictures/{img_name}"
        if full_path not in existing_paths:
            entry = ET.SubElement(root, qname('manifest', 'file-entry'))
            entry.set(qname('manifest', 'full-path'), full_path)
            entry.set(qname('manifest', 'media-type'), 'image/png')
            
    return ET.tostring(root, encoding='utf-8', xml_declaration=True)

# ==============================================================================
# 7. PIPELINE PRINCIPAL DE GERAÇÃO
# ==============================================================================
def main():
    MAX_IMG_W = 16.50
    image_catalog = {
        "fig1_arquitetura_prototipo_triade_n8n.png": {
            "caption": "Figura 1 — Arquitetura Executiva do Protótipo Funcional (Tríade Olist em n8n + RAG + Guardrails + HITL)"
        },
        "fig2_evolucao_qualidade_v1_vs_v1_1.png": {
            "caption": "Figura 2 — Avaliação Experimental nos 16 Cenários: Baseline (v1.0) vs. Otimizada (v1.1)"
        },
        "fig3_waterfall_latencia_rca_spans.png": {
            "caption": "Figura 3 — Observabilidade Granular em 6 Spans & Estudo de Causa Raiz (OLIST-SC-12)"
        },
        "fig4_curva_oscilacao_csat_fcr_6semanas.png": {
            "caption": "Figura 4 — Monitoramento Longitudinal da Experiência do Usuário (CSAT, FCR e Reformulações em 6 Semanas)"
        },
        "fig5_governanca_hitl_e_finops_caching.png": {
            "caption": "Figura 5 — Precisão de Revisão Humana (HITL) e Economia FinOps com Prompt Caching"
        },
        "fig6_matriz_selecao_plataformas_fase3.png": {
            "caption": "Figura 6 — Benchmarking Ponderado de Plataformas Low-Code/No-Code (Framework Ideal — Capítulo 2)"
        },
        "n8n_Canvas_1.png": {
            "caption": "Evidência Visual 1 — Canvas Oficial do Workflow Publicado no n8n (12 Nós Integrados + Rota Dual Gemini)"
        },
        "Painel Funcional Olist_Tela1.png": {
            "caption": "Evidência Visual 2 — Cockpit Interativo Olist: Visão Geral, Disparo n8n Docker e Cards dos 6 Spans"
        },
        "Painel Funcional Olist_Tela2.png": {
            "caption": "Evidência Visual 3 — Seletor Completo dos 16 Cenários Benchmark + Teste 1 Reativo + Teste 2 Proativo"
        },
        "Painel Funcional Olist_Tela3.png": {
            "caption": "Evidência Visual 4 — Payload JSON de Entrada, Resposta Estruturada, Rubrica 3/3 e Cascata de 6 Spans"
        },
        "Painel Funcional Olist_Tela4.png": {
            "caption": "Evidência Visual 5 — Documentos RAG Recuperados, Telemetria HITL e Painel CSAT/FCR (Etapa 6B)"
        },
        "Painel Funcional Olist_Tela5.png": {
            "caption": "Evidência Visual 6 — Painel Consolidado dos 13 Guardrails de Segurança em Produção Auditados"
        },
    }

    # Calcular dimensões proporcionais
    for img_name, info in image_catalog.items():
        img_path = os.path.join(ASSETS_DIR, img_name)
        if os.path.exists(img_path):
            with Image.open(img_path) as im:
                w_px, h_px = im.size
                ratio = w_px / h_px
                if ratio >= 1.5:
                    disp_w = MAX_IMG_W
                elif ratio >= 1.2:
                    disp_w = 15.5
                elif ratio >= 0.95:
                    disp_w = 13.5
                else:
                    disp_w = 12.0
                
                disp_h = disp_w / ratio
                # Limitar altura máxima para não estourar página
                if disp_h > 15.0:
                    disp_h = 15.0
                    disp_w = disp_h * ratio
                
                info['display_w'] = disp_w
                info['display_h'] = disp_h
                info['file_path'] = img_path
        else:
            print(f"AVISO: Imagem não encontrada: {img_path}")
            info['display_w'] = 15.0
            info['display_h'] = 9.0
            info['file_path'] = None

    with open(MD_PATH, 'r', encoding='utf-8') as f:
        md_content = f.read()

    with zipfile.ZipFile(TEMPLATE_ODT_PATH, 'r') as z_in:
        template_files = {name: z_in.read(name) for name in z_in.namelist()}

    styles_xml_str = template_files['styles.xml'].decode('utf-8')
    new_styles_xml = update_styles_xml(styles_xml_str)
    template_files['styles.xml'] = new_styles_xml

    manifest_xml_str = template_files['META-INF/manifest.xml'].decode('utf-8')
    new_manifest_xml = update_manifest_xml(manifest_xml_str, image_catalog)
    template_files['META-INF/manifest.xml'] = new_manifest_xml

    template_content_xml_str = template_files['content.xml'].decode('utf-8')
    new_content_xml = create_content_xml(template_content_xml_str, md_content, image_catalog)
    template_files['content.xml'] = new_content_xml

    for img_name, info in image_catalog.items():
        if info['file_path'] and os.path.exists(info['file_path']):
            with open(info['file_path'], 'rb') as f:
                template_files[f"Pictures/{img_name}"] = f.read()

    with zipfile.ZipFile(OUTPUT_ODT_PATH, 'w') as z_out:
        if 'mimetype' in template_files:
            z_out.writestr('mimetype', template_files['mimetype'], compress_type=zipfile.ZIP_STORED)
        
        for fname, data in template_files.items():
            if fname != 'mimetype':
                z_out.writestr(fname, data, compress_type=zipfile.ZIP_DEFLATED)

    print(f"Sucesso! Arquivo ODT gerado em: {OUTPUT_ODT_PATH}")
    file_size_mb = os.path.getsize(OUTPUT_ODT_PATH) / (1024 * 1024)
    print(f"Tamanho do arquivo: {file_size_mb:.2f} MB")

    # Conversão automática para PDF via LibreOffice headless
    soffice_path = r"C:\Program Files\LibreOffice\program\soffice.exe"
    if os.path.exists(soffice_path):
        print(f"\nConvertendo ODT para PDF com LibreOffice headless...")
        import subprocess
        cmd = [soffice_path, "--headless", "--convert-to", "pdf", OUTPUT_ODT_PATH, "--outdir", BASE_DIR]
        res = subprocess.run(cmd, capture_output=True, text=True)
        if res.returncode == 0:
            pdf_path = os.path.join(BASE_DIR, "relatorio_executivo_fase3.pdf")
            print(f"Sucesso! PDF gerado em: {pdf_path}")
            if os.path.exists(pdf_path):
                print(f"Tamanho do PDF: {os.path.getsize(pdf_path)/(1024*1024):.2f} MB")
        else:
            print(f"Aviso na conversão para PDF: {res.stderr}")

if __name__ == '__main__':
    main()
