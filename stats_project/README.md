# HCL Project — Statistical Tests for Quality & Productivity Analysis

**Project Title:** Applying Basic Statistical Tests for Quality & Productivity Analysis in Engineering  
**Subject:** Data Analysis  
**Course:** BCA  
**Submitted By:** Tanisha, Ujjwal, Sneha, Suyash, Tanishque  
**Semester:** 4th  
**College:** DBS Global University  
**Academic Year:** 2025-26  

---

## Modules

| Module | Test | Scenario |
|--------|------|----------|
| Module 1 | Independent t-Test | Compare production time of Machine X vs Machine Y |
| Module 2 | Chi-Square Test | Customer satisfaction vs service type (Basic/Standard/Premium) |
| Module 3 | Pearson Correlation | Machine room temperature vs daily product defects |

---

## How to Run

**1. Install dependencies**
```
pip install -r requirements.txt
```

**2. Run the project**
```
python main.py
```

**3. Output**  
Graphs are saved in the `outputs/` folder:
- `module1_boxplot.png`
- `module2_bar.png`
- `module3_scatter.png`

---

## Results Summary

| Module | Test | Key Finding | Decision |
|--------|------|-------------|----------|
| 1 | t-Test | Machine X is 2.59 min faster on average | Reject H₀ (p < 0.000001) |
| 2 | Chi-Square | Satisfaction depends on service type | Reject H₀ (p = 0.002) |
| 3 | Correlation | Very strong positive link (r = 0.988) | Significant (p < 0.000001) |
