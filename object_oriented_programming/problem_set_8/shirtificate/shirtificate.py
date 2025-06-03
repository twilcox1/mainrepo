from fpdf import FPDF

class PDF(FPDF):
    def header(self):
        self.image(".../problem_set_8/shirt.png")
