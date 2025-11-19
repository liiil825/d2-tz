# 元素选择器配置
# 时间选择器
CURRENT_TIME_SELECTORS = [
    {"type": "CSS", "selector": "#current-time", "description": "当前时间ID选择器"},
]

NEXT_TIME_SELECTORS = [
    {"type": "CSS", "selector": "#next-time", "description": "下一时间ID选择器"},
]

CURRENT_TZ_SELECTORS = [

    {"type": "CSS", "selector": "#a2x", "description": "当前恐怖地带ID选择器(a2x)"},
    {"type": "CSS", "selector": "#current-tz", "description": "主要ID选择器"},
    {"type": "CSS", "selector": ".current-terror-zone", "description": "类选择器"},
    {"type": "CSS", "selector": "[data-current-tz]", "description": "数据属性选择器"},
    {"type": "XPath", "selector": "//*[contains(text(), 'Current Terror Zone')]/following-sibling::*", "description": "文本内容相关XPath"},
    {"type": "XPath", "selector": "//*[contains(@class, 'terror') and contains(@class, 'current')]", "description": "组合类XPath"},
]

NEXT_TZ_SELECTORS = [
    {"type": "CSS", "selector": "#x2a", "description": "下一个恐怖地带ID选择器(x2a)"},
    {"type": "CSS", "selector": "#next-tz", "description": "下一个恐怖地带ID选择器"},
    {"type": "CSS", "selector": ".next-terror-zone", "description": "下一个恐怖地带类选择器"},
    {"type": "CSS", "selector": "[data-next-tz]", "description": "下一个恐怖地带数据属性选择器"},
    {"type": "XPath", "selector": "//*[contains(text(), 'Next Terror Zone')]/following-sibling::*", "description": "下一个恐怖地带文本相关XPath"},
]

REFRESH_SELECTORS = [
    {"type": "CSS", "selector": "#next-refresh", "description": "刷新时间ID选择器"},
    {"type": "CSS", "selector": ".refresh-time", "description": "刷新时间类选择器"},
    {"type": "XPath", "selector": "//*[contains(text(), 'Next refresh')]/following-sibling::*", "description": "刷新时间XPath"},
    {"type": "XPath", "selector": "//*[contains(@class, 'refresh') and contains(@class, 'time')]", "description": "刷新时间组合类"},
    {"type": "XPath", "selector": "//*[contains(text(), 'refresh') or contains(text(), '刷新')]", "description": "包含刷新关键词的元素"},
]