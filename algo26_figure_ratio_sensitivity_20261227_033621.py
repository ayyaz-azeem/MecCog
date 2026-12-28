"""Sensitivity of ratios to reading published bars and boxplot medians.

Usage: python algo26_figure_ratio_sensitivity_20261227_033621.py
Inputs are vertical pixel coordinates manually read from the images below.
Preserve their native sizes. The two Hellén PDF clips are rendered by PyMuPDF
from zero-based pages 6 and 12, at 200 and 310 dpi respectively, with clip
rectangles (18,350,320,636) and (206,400,414,590) in PDF points. A line center
can move independently of the others. The bounds are a resolution check,
not confidence limits. P values and sample counts are read separately.
"""
# name: zero, reference tick, tick value, E3 y, E4 y, pixel uncertainty
PANELS={
    # PMC13228211.1/nihpp-2026.05.22.726347v1-f0002.jpg
    'Gevorgyan 2I RAB7': (747.5,673,1,672,690.5,1),
    'Gevorgyan 2K LAMP1': (989,914.5,1,919,930.5,1),
    # PMC13228211.1/nihpp-2026.05.22.726347v1-f0003.jpg
    'Gevorgyan 3H unsaturation': (966,845.5,1,845.5,897,1),
    # PMC12131611.1/PMC12131611.1.pdf, basal conditions or Aβ42 as labeled
    'Hellen 1H basal substrate': (485,292,200000,370,430,2),
    'Hellen 1L basal dextran': (792,588,1500,699,757,2),
    'Hellen 4H Aβ42 galectin': (461,199,2.5,428,309,2),
    # Supplementary DOCX, word/media/image3.png and image4.png on white.
    # Read S3C in the region x=55–100%, y=21–48% rendered 570 pixels wide.
    # Read S4B in the top 40% at 1200 pixels wide.
    'Hellen S3C cholesterol': (353,133,40,210.5,261.5,2),
    'Hellen S4B Aβ42 droplets': (473,233,0.15,427,399,2),
}
def read(zero,tick,amount,e3,e4,delta):
    scale=amount/(zero-tick)
    ratios=[(zero+z-e4-b)/(zero+z-e3-a)
            for z in (-delta,delta) for a in (-delta,delta) for b in (-delta,delta)]
    return ((zero-e3)*scale,(zero-e4)*scale,(zero-e4)/(zero-e3),min(ratios),max(ratios))

if __name__=='__main__':
    print('Panel, E3, E4, ratio, minimum, maximum')
    for name,params in PANELS.items():
        r=read(*params)
        print(name,*(f'{x:.4g}' for x in r),sep=', ')
