#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Jul 13 10:40:46 2023

@author: aidencamilleri
"""
from PIL import Image
import pytesseract
from pdf2image import convert_from_path

pytesseract.pytesseract.tesseract_cmd = r'/usr/local/Cellar/tesseract/5.3.2/bin/tesseract'

def turnImages(path):
    images = convert_from_path(path, poppler_path= '/usr/local/bin')
    convertedImages = []
    for image in images:
        convertedImages.append(pytesseract.image_to_string(image))
    return convertedImages

def removeEndsBlanks(array):
    for i in array:
        if i.find("CW M") != -1 or i.find("CWM") != -1 or i.isspace():
            array.remove(i)
    return array
        
def parseBonds(imageStrings):
    bonds = []
    for string in imageStrings:
        if string.find("Corporate Bonds") != -1:
            body = string.split("Corporate Bonds")[1]
        elif string.find("Bonds - continued") != -1:
            body = string.split("Bonds - continued")[1]
        else:
            print("error in parseBonds code 1")
        bodySplit = body.split("Acct: ")
        for bond in bodySplit:
            bond = bond.strip("1234567890., \n")
            bonds.append(bond)
            bonds = removeEndsBlanks(bonds)
    return bonds
        
        

class Bond:
    def __init__(self, companyName, cusip, noShares, unitPrice, marketValue, taxCostBasis, estAnnualIncome, accruedIncome, yieldAtMarket):
        self.companyName = companyName
        self.cusip = cusip
        self.noShares = noShares
        self.unitPrice = unitPrice
        self.marketValue = marketValue
        self.taxCostBasis = taxCostBasis
        self.estAnnualIncome = estAnnualIncome
        self.accruedIncome = accruedIncome
        self.yieldAtMarket = yieldAtMarket


convertedImages = turnImages('/Users/aidencamilleri/Desktop/Bonds.pdf')
bonds = parseBonds(convertedImages)