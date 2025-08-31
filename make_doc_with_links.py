from docx import Document
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.opc.constants import RELATIONSHIP_TYPE as RT

def add_hyperlink(paragraph, text, url):
    part = paragraph.part
    r_id = part.relate_to(url, RT.HYPERLINK, is_external=True)
    hyperlink = OxmlElement('w:hyperlink')
    hyperlink.set(qn('r:id'), r_id)
    new_run = OxmlElement('w:r')
    rPr = OxmlElement('w:rPr')
    color = OxmlElement('w:color'); color.set(qn('w:val'), '0000FF')
    u = OxmlElement('w:u'); u.set(qn('w:val'), 'single')
    rPr.append(color); rPr.append(u)
    new_run.append(rPr)
    text_el = OxmlElement('w:t'); text_el.text = text
    new_run.append(text_el)
    hyperlink.append(new_run)
    paragraph._p.append(hyperlink)
    return hyperlink

if __name__ == "__main__":
    doc = Document()
    doc.add_heading("构造大模型微调数据集 教案 — 参考链接", level=1)
    links = [
        ("Ollama 模型检索", "https://ollama.com/search"),
        ("LLaMA-Factory GitHub 主页", "https://github.com/hiyouga/LLaMA-Factory/blob/main/README_zh.md"),
        ("BELLE 中文指令微调数据集", "https://huggingface.co/datasets/BelleGroup/train_2M_CN/viewer/default/train?row=6&views%5B%5D=train"),
        ("LLaMA-Factory 数据准备文档", "https://llamafactory.readthedocs.io/zh-cn/latest/getting_started/data_preparation.html"),
        ("高中数学题推理数据集（和鲸）", "https://www.heywhale.com/mw/dataset/684a61dabe751fb8609caf47"),
        ("Easy Dataset 使用文档", "https://docs.easy-dataset.com/an-zhuang-he-shi-yong"),
        ("阿里云百炼 大模型API平台", "https://bailian.console.aliyun.com/"),
        ("MinerU 文档解析", "https://mineru.net/")
    ]
    for title, url in links:
        p = doc.add_paragraph()
        add_hyperlink(p, title, url)
        p.add_run("  " + url)
    doc.save("大模型微调数据集教案_with_links.docx")
    print("生成完成：大模型微调数据集教案_with_links.docx")
