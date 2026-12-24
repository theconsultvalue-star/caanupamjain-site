---
title: Should you buy that machine? Payback, NPV and IRR made simple
date: 2026-12-28
image_alt: "A machine with blue gears beside five stacks of coins that grow taller"
topic: Strategy and capex
summary: A ₹20 lakh machine saves ₹6 lakh a year. Three simple tests show whether it is worth buying.
question: What is the last big purchase you made, and did it pay back as fast as you expected?
---
A machine is worth buying if the cash it brings in is worth more than the cash you pay, after allowing for time. Three tests help you check.

## The example

A machine costs ₹20 lakh and saves ₹6 lakh a year for five years. You can then sell it for ₹2 lakh. Your money costs you 12% a year. Tax comes in at the end.

## Test 1: Payback

₹20 lakh ÷ ₹6 lakh = **3.3 years** to recover your money. It is quick and useful, but it ignores everything after that point.

## Test 2: Net present value (NPV)

Money received later is worth less than money today. NPV converts every future amount into today's value.

| Item | Today's value, ₹ lakh |
| --- | ---: |
| ₹6 lakh a year for 5 years, at 12% | 21.63 |
| ₹2 lakh resale after 5 years, at 12% | 1.13 |
| Less: cost today | (20.00) |
| **NPV** | **2.76** |

NPV is positive, so the machine earns more than your 12% cost of money.

Here is the same sum year by year, in ₹ lakh:

| Year | Cash | Factor at 12% | Today's value | Running total |
| ---: | ---: | ---: | ---: | ---: |
| 0 | (20.0) | 1.0000 | (20.00) | (20.00) |
| 1 | 6.0 | 0.8929 | 5.36 | (14.64) |
| 2 | 6.0 | 0.7972 | 4.78 | (9.86) |
| 3 | 6.0 | 0.7118 | 4.27 | (5.59) |
| 4 | 6.0 | 0.6355 | 3.81 | (1.78) |
| 5 | 8.0, with resale | 0.5674 | 4.54 | 2.76 |

After allowing for time, the money comes back only in year five, not in 3.3 years.

## Test 3: Internal rate of return (IRR)

IRR is the yearly return the machine earns. Here it is about **17.2%**, against a cost of money of 12%. In Excel, use `=NPV()` and `=IRR()` for both tests.

## Now try to break it

Suppose the saving is ₹5 lakh a year instead of ₹6 lakh. NPV becomes about −₹0.84 lakh. A shortfall of one-sixth turns a good purchase into a bad one, so check the savings figure harder than anything else.

| What changes | NPV, ₹ lakh | IRR | Buy? |
| --- | ---: | ---: | --- |
| Nothing | 2.76 | 17.2% | Yes |
| Saving falls 10% | 0.60 | 13.2% | Barely |
| Saving falls 20% | (1.56) | 8.9% | No |
| Machine lasts 4 years, not 5 | (0.50) | 10.8% | No |
| Cost of money is 15% | 1.11 | 17.2% | Yes |

The lowest yearly saving that still works is about **₹5.23 lakh**. Ask yourself one question: how sure am I of that figure?

## What tax does

Tax takes part of the saving, but depreciation gives some back. With tax at 25% and depreciation at 15% on the falling balance:

| | Before tax | After tax |
| --- | ---: | ---: |
| Cash in year 1 | ₹6.00 lakh | ₹5.25 lakh |
| IRR | 17.2% | 10.9% |

Compare like with like. A 12% loan costs about 9% after tax, because interest reduces your tax. So 10.9% against 9% is still a yes, but a much closer one. This leaves out tax on the resale.

## Common mistakes

- Taking the seller's savings figure without testing it
- Leaving out installation, training and repairs
- Assuming the machine runs full from the first day
- Using payback alone

## Checklist

- Ask two existing users what they really save
- Rework the numbers with savings 20% lower
- Compare buying with leasing and with outsourcing
- Include tax effects before the final decision
