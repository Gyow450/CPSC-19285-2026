import os


from docx import Document
from docx.document import Document as DocumentObject
from docxtpl import DocxTemplate
from scipy.fftpack import cs_diff
# from lxml import etree # type: ignore

from src.data import CPSC_Data, PipCalculate,B_matrix

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TEMPLATE_PATH = os.path.join(BASE_DIR, r"docx_templates\模板.docx")
# M_NS = "http://schemas.openxmlformats.org/officeDocument/2006/math"

def _docx_edit( result: PipCalculate ,matrix:B_matrix)-> DocxTemplate:

    matrix_values_list , _ , score,r_text, ver , data_obj = result.calculate()
    _,b_matrix,lambda_max,ci,cr= matrix.validate()
    
    pmr_values = matrix_values_list.flatten().tolist() + ver.tolist() + [score]
    bmv_values:list[float] = matrix.flatten().tolist() + b_matrix.flatten().tolist() + [lambda_max,ci,ci,cr]
    
    doc = Document(TEMPLATE_PATH)
    mts = doc.element.xpath('.//m:t[text()="PMR"]')
    nts = doc.element.xpath('.//m:t[text()="BMV"]')
    for idx,mt in enumerate(mts):
        mt.text = str(pmr_values[idx])
    for idx,mt in enumerate(nts):
        mt.text = str(round(bmv_values[idx],4))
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
    

    