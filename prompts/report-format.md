Write a JSON object in zh-Hant-TW, without Markdown code fences. An ID such as s1 refers to exactly one entry in sources. Use a URL actually found by web search. No invented URLs, missing source IDs or local links. Return the following keys using these shapes:
- title, thesis, lead: strings. answer: two or three short paragraphs (array of strings). Supply lead_sources and answer_sources as lists of source IDs for these passages.
- cards: exactly three {value,label,period,source}. Format the value with its unit if needed.
- sections: array of {heading,paragraphs:[string],sources:[id],takeaway}. Include a Taiwan section and a concrete answer at the end of each section. State dates and attribution near any numbers. Order figures to match these sections.
- claims: [{claim,verdict,reason,sources:[id]}].
- sides: {support:[{text,sources:[id]}],counter:[{text,sources:[id]}]}.
- gaps: [{question,searched,answer,sources:[id]}].
- sources: [{id,title,url,period,kind}]. Distinguish dated originals, reported accounts and theoretical examples. Reference the input as an unverified claim; it cannot establish a fact independently.
- figures: six or more {section,title,unit,note,rows:[{label,value,period,source}]}. Set section to the zero-based index of its related case section. A JSON number produces a quantitative bar; a short string produces a labeled schematic. Do not mix units in quantitative figures. Give baseline/calculation/method in note. Include at least one substantive alternative explanation. Do not use fabricated values or unexplained rankings.
- data: [{label,value,unit,period,source,note}]. Include all verified numeric observations and all versions; explain discrepancies. The renderer also includes cards and figure data in the appendix.
