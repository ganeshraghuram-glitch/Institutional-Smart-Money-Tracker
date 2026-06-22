"""Universe of India's top investors, institutions, and analysts to track."""

SUPER_INVESTORS = {
    "Rakesh Jhunjhunwala Legacy (RARE Enterprises)": {
        "type": "super_investor",
        "known_for": "value + growth, long horizon",
        "search_terms": ["RARE Enterprises portfolio 2025", "Rekha Jhunjhunwala holdings change"],
        "sectors": ["Banking", "Aviation", "Retail"],
    },
    "Vijay Kedia": {
        "type": "super_investor",
        "known_for": "SMILE stocks — small, medium, large emerging",
        "search_terms": ["Vijay Kedia portfolio new buys 2025", "Vijay Kedia stock picks"],
        "sectors": ["Midcap", "Consumer", "Industrial"],
    },
    "Dolly Khanna": {
        "type": "super_investor",
        "known_for": "undiscovered smallcaps before they run",
        "search_terms": ["Dolly Khanna portfolio latest", "Dolly Khanna new stock purchase"],
        "sectors": ["Smallcap", "Chemicals", "Agri"],
    },
    "Ashish Kacholia": {
        "type": "super_investor",
        "known_for": "hidden gems — microcap to midcap",
        "search_terms": ["Ashish Kacholia portfolio new buys", "Ashish Kacholia shareholding change"],
        "sectors": ["Smallcap", "IT", "Niche manufacturing"],
    },
    "Porinju Veliyath": {
        "type": "super_investor",
        "known_for": "contrarian, deep value, forgotten stocks",
        "search_terms": ["Porinju Veliyath portfolio 2025", "Porinju stock picks latest"],
        "sectors": ["Value", "Smallcap", "Real estate"],
    },
    "Madhusudan Kela": {
        "type": "super_investor",
        "known_for": "macro themes, large cap conviction",
        "search_terms": ["Madhusudan Kela portfolio buys", "Madu Kela stock recommendations"],
        "sectors": ["Largecap", "Pharma", "BFSI"],
    },
    "Radhakishan Damani (DMart founder)": {
        "type": "super_investor",
        "known_for": "retail, FMCG, long term compounders",
        "search_terms": ["Radhakishan Damani portfolio holdings", "RK Damani stock buys"],
        "sectors": ["Retail", "FMCG", "VST"],
    },
    "Nemish Shah (ENAM)": {
        "type": "super_investor",
        "known_for": "quality growth at reasonable price",
        "search_terms": ["Nemish Shah ENAM portfolio", "Nemish Shah stock holdings"],
        "sectors": ["Quality growth", "BFSI"],
    },
    "Basant Maheshwari": {
        "type": "super_investor",
        "known_for": "growth stocks, consumer discretionary",
        "search_terms": ["Basant Maheshwari portfolio 2025", "Basant Maheshwari stock picks"],
        "sectors": ["Consumer", "Retail", "QSR"],
    },
    "Mukul Agrawal": {
        "type": "super_investor",
        "known_for": "smallcap multibaggers",
        "search_terms": ["Mukul Agrawal portfolio new buys", "Mukul Agrawal shareholding"],
        "sectors": ["Smallcap", "Specialty"],
    },
}

TOP_FII = {
    "Government of Singapore": {
        "type": "FII",
        "aum": "Large sovereign",
        "search_terms": ["Government of Singapore India holdings change",
                        "GIC Singapore NSE stake change 2025"],
    },
    "Europacific Growth Fund": {
        "type": "FII",
        "aum": "Large US fund",
        "search_terms": ["Europacific Growth Fund India portfolio",
                        "Capital Group India holdings"],
    },
    "Vanguard": {
        "type": "FII",
        "aum": "Global passive giant",
        "search_terms": ["Vanguard India ETF holdings change", "Vanguard NSE stocks"],
    },
    "BlackRock": {
        "type": "FII",
        "aum": "World's largest asset manager",
        "search_terms": ["BlackRock India holdings change 2025", "iShares India portfolio"],
    },
    "Mirae Asset": {
        "type": "FII",
        "aum": "Korean mega fund",
        "search_terms": ["Mirae Asset India portfolio change", "Mirae Global India holdings"],
    },
    "Nomura": {
        "type": "FII",
        "aum": "Japanese investment bank",
        "search_terms": ["Nomura India portfolio 2025", "Nomura NSE holdings change"],
    },
    "Morgan Stanley": {
        "type": "FII",
        "aum": "US investment bank",
        "search_terms": ["Morgan Stanley India portfolio", "Morgan Stanley NSE stake"],
    },
    "CLSA": {
        "type": "FII",
        "aum": "Asia-focused research house",
        "search_terms": ["CLSA India top picks 2025", "CLSA India portfolio change"],
    },
}

TOP_DOMESTIC_MF = {
    "SBI Mutual Fund": {
        "type": "domestic_MF",
        "aum_cr": 1000000,
        "search_terms": ["SBI Mutual Fund new buys portfolio change",
                        "SBI MF top holdings quarterly"],
    },
    "HDFC Mutual Fund": {
        "type": "domestic_MF",
        "aum_cr": 700000,
        "search_terms": ["HDFC Mutual Fund new stock buys", "HDFC MF portfolio change quarterly"],
    },
    "ICICI Prudential MF": {
        "type": "domestic_MF",
        "aum_cr": 900000,
        "search_terms": ["ICICI Prudential MF portfolio change", "ICICI MF new buys quarterly"],
    },
    "Nippon India MF": {
        "type": "domestic_MF",
        "aum_cr": 500000,
        "search_terms": ["Nippon India MF portfolio change", "Nippon MF new stock picks"],
    },
    "Axis Mutual Fund": {
        "type": "domestic_MF",
        "aum_cr": 300000,
        "search_terms": ["Axis MF portfolio change new buys", "Axis Mutual Fund top picks"],
    },
    "Kotak Mutual Fund": {
        "type": "domestic_MF",
        "aum_cr": 400000,
        "search_terms": ["Kotak MF portfolio change", "Kotak Mutual Fund new investments"],
    },
    "DSP Mutual Fund": {
        "type": "domestic_MF",
        "aum_cr": 150000,
        "search_terms": ["DSP MF portfolio change", "DSP Mutual Fund new buys quarterly"],
    },
    "Mirae Asset MF India": {
        "type": "domestic_MF",
        "aum_cr": 200000,
        "search_terms": ["Mirae Asset India MF portfolio", "Mirae MF new stock additions"],
    },
    "Quant Mutual Fund": {
        "type": "domestic_MF",
        "aum_cr": 100000,
        "search_terms": ["Quant MF portfolio change", "Quant Mutual Fund momentum picks"],
    },
    "Motilal Oswal MF": {
        "type": "domestic_MF",
        "aum_cr": 80000,
        "search_terms": ["Motilal Oswal MF portfolio change", "Motilal MF new buys"],
    },
}

TOP_PMS = {
    "Marcellus Investment (Saurabh Mukherjea)": {
        "type": "PMS",
        "style": "Coffee Can — quality compounders",
        "search_terms": ["Marcellus Investment portfolio change",
                        "Saurabh Mukherjea stock picks 2025"],
    },
    "ASK Investment Managers": {
        "type": "PMS",
        "style": "Growth at reasonable price",
        "search_terms": ["ASK Investment portfolio change", "ASK PMS new buys"],
    },
    "Ambit Capital PMS": {
        "type": "PMS",
        "style": "Clean accounting, high ROCE",
        "search_terms": ["Ambit Capital portfolio picks", "Ambit PMS new investments"],
    },
    "White Oak Capital (Prashant Khemka)": {
        "type": "PMS",
        "style": "Bottom-up stock picking",
        "search_terms": ["White Oak Capital portfolio", "Prashant Khemka stock picks 2025"],
    },
    "Alchemy Capital (Hiren Ved)": {
        "type": "PMS",
        "style": "Growth momentum",
        "search_terms": ["Alchemy Capital portfolio change", "Hiren Ved stock picks"],
    },
    "IIFL PMS": {
        "type": "PMS",
        "style": "Multi-cap growth",
        "search_terms": ["IIFL PMS portfolio change", "IIFL investment portfolio 2025"],
    },
}

TOP_ANALYSTS = {
    "Motilal Oswal Research": {
        "type": "analyst_firm",
        "known_for": "Midcap discovery, sector rotation calls",
        "search_terms": ["Motilal Oswal top stock picks 2025",
                        "Motilal Oswal new buy recommendations"],
    },
    "Kotak Securities Research": {
        "type": "analyst_firm",
        "known_for": "Large cap, banking sector",
        "search_terms": ["Kotak Securities top picks", "Kotak Research new recommendations"],
    },
    "ICICI Securities Research": {
        "type": "analyst_firm",
        "known_for": "Broad coverage, retail favorites",
        "search_terms": ["ICICI Securities top stock picks", "ICICI Research recommendations 2025"],
    },
    "HDFC Securities Research": {
        "type": "analyst_firm",
        "known_for": "Retail investor favorites",
        "search_terms": ["HDFC Securities top picks", "HDFC Research new buys"],
    },
    "Nuvama Research (Edelweiss)": {
        "type": "analyst_firm",
        "known_for": "Alternative assets, midcap",
        "search_terms": ["Nuvama Research top picks", "Edelweiss Research recommendations"],
    },
    "JM Financial Research": {
        "type": "analyst_firm",
        "known_for": "Banking, NBFC deep dives",
        "search_terms": ["JM Financial top stock picks", "JM Financial Research recommendations"],
    },
    "Prabhudas Lilladher": {
        "type": "analyst_firm",
        "known_for": "Retail, FMCG, auto coverage",
        "search_terms": ["Prabhudas Lilladher top picks 2025", "PL Research recommendations"],
    },
    "Sharekhan Research": {
        "type": "analyst_firm",
        "known_for": "Retail investor picks",
        "search_terms": ["Sharekhan top stock picks", "Sharekhan Research buys 2025"],
    },
    "Axis Securities Research": {
        "type": "analyst_firm",
        "known_for": "Midcap growth, defence",
        "search_terms": ["Axis Securities top picks 2025", "Axis Research recommendations"],
    },
    "CLSA India Research": {
        "type": "analyst_firm",
        "known_for": "FII-grade research, macro",
        "search_terms": ["CLSA India top picks", "CLSA India research recommendations 2025"],
    },
    "UBS India Research": {
        "type": "analyst_firm",
        "known_for": "Global perspective on India",
        "search_terms": ["UBS India top picks", "UBS India research 2025"],
    },
    "Jefferies India": {
        "type": "analyst_firm",
        "known_for": "Contrarian, value calls",
        "search_terms": ["Jefferies India top picks", "Jefferies India research recommendations"],
    },
    "Macquarie India": {
        "type": "analyst_firm",
        "known_for": "Infrastructure, utilities",
        "search_terms": ["Macquarie India top picks", "Macquarie Research India recommendations"],
    },
    "Goldman Sachs India": {
        "type": "analyst_firm",
        "known_for": "Macro, large cap",
        "search_terms": ["Goldman Sachs India top picks", "Goldman Sachs India portfolio 2025"],
    },
    "Bernstein India": {
        "type": "analyst_firm",
        "known_for": "Long-term structural themes",
        "search_terms": ["Bernstein India top picks", "Bernstein Research India 2025"],
    },
}

# Combine all for easy iteration
ALL_TRACKERS = {
    **SUPER_INVESTORS,
    **TOP_FII,
    **TOP_DOMESTIC_MF,
    **TOP_PMS,
    **TOP_ANALYSTS,
}

MY_PORTFOLIO = [
    "HAL", "BDL", "MAZDOCK", "COCHINSHIP", "DATAPATTNS", "ZENTEC",
    "BHARATFORG", "MTARTECH", "MIDHANI", "BEML", "SOLARINDS", "ETERNAL",
    "SUZLON", "VBL", "ATHERENERG", "BAJFINANCE", "HDFCBANK", "INDIGO",
    "IOC", "IRCTC", "HINDCOPPER", "GMDCLTD", "MODEFENCE", "NIFTYBEES",
    "SILVERBEES", "M&M",
]
