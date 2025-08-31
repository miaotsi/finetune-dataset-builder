# Finetune Dataset Builder

本项目提供从文档/公开数据构造大模型微调数据集（Alpaca/ShareGPT 格式）的工具。

## 功能
- 生成带可点击超链的 Word 教案 (`make_doc_with_links.py`)
- 从 PDF/Docx 文档切分 chunk 并用 LLM 生成 Q&A (`prepare_dataset.py`)
- JSONL 数据集合法性校验 (`validate_jsonl.py`)
- Alpaca → ShareGPT 对话格式转换 (`convert_alpaca_to_sharegpt.py`)

## 安装依赖
```bash
pip install -r requirements.txt
```

## 使用示例
1. **生成带超链 Word 文档**
```bash
python make_doc_with_links.py
```

2. **构造微调数据集**
```bash
export OPENAI_API_KEY=你的API密钥   # 或改为阿里云百炼接口
python prepare_dataset.py
```

3. **校验输出数据**
```bash
python validate_jsonl.py examples/out_data/train.jsonl
```

4. **格式转换 (Alpaca → ShareGPT)**
```bash
python convert_alpaca_to_sharegpt.py examples/out_data/train.jsonl sharegpt.jsonl
```

## 数据格式说明
- **Alpaca 格式**
```json
{"instruction":"请总结这段话","input":"...","output":"要点1; 要点2"}
```
- **ShareGPT 对话格式**
```json
{"messages":[
  {"role":"user","content":"问题"},
  {"role":"assistant","content":"回答"}
]}
```

## dataset_info.json 示例
```json
{
  "name": "my_alpaca_cn",
  "file_name": "examples/out_data/all.jsonl",
  "file_type": "jsonl",
  "columns": ["instruction","input","output"]
}
```
