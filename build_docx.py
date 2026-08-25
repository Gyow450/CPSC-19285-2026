import os


from docx import Document
from docx.document import Document as DocumentObject
from docxtpl import DocxTemplate
from scipy.fftpack import cs_diff
# from lxml import etree # type: ignore

from src.data import CPSC_Data, PipCalculate

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TEMPLATE_PATH = os.path.join(BASE_DIR, r"docx_templates\模板.docx")
# M_NS = "http://schemas.openxmlformats.org/officeDocument/2006/math"

def _docx_edit( result: PipCalculate )-> DocxTemplate:

    matrix_values_list , _ , score,r_text, ver , data_obj = result.calculate()
    values_list = matrix_values_list.flatten().tolist() + ver.tolist() + [score]

    doc = Document(TEMPLATE_PATH)
    mts = doc.element.xpath('.//m:t[text()="PMR"]')
    for idx,mt in enumerate(mts):
        mt.text = str(values_list[idx])
    doc.save(os.path.join(BASE_DIR, "temp.docx"))
    docx = DocxTemplate(os.path.join(BASE_DIR, "temp.docx"))

    data_dict = data_obj.model_dump( by_alias = True )
    title_list = [] 
    for group_name,keys in CPSC_Data.group_dict().items():
        temp_list = []
        for key in keys:
            if data_dict[key] is not None:
                temp_list.append(f"{key} ：{data_dict[key]}")
        title_list += [ {"数据":'，'.join(temp_list) } ]
    docx.render({'结论文本': r_text, 'pip_stats': title_list})
    return docx

if __name__ == "__main__":
    matirx = [
        [1, 2, 3, 4],
        [5, 6, 7, 8],
        [9, 10, 11, 12],
        [13, 14, 15, 16],
        [17, 18, 19, 20],
    ]
    ver = [2, 4, 6, 8]
    
    r_text = ''
    temp_docx = os.path.join(BASE_DIR, "temp.docx")
    

    