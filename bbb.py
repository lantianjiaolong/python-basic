# 生成随机折线图
import random
from pyecharts import options as opts
from pyecharts.charts import Line

# 生成随机数据
categories = ["周一", "周二", "周三", "周四", "周五", "周六", "周日"]
data1 = [random.randint(50, 200) for _ in range(7)]
data2 = [random.randint(50, 200) for _ in range(7)]

# 创建折线图对象
line_chart = Line(init_opts=opts.InitOpts(width="1000px", height="600px"))

# 添加数据
line_chart.add_xaxis(categories)
line_chart.add_yaxis("系列1", data1)
line_chart.add_yaxis("系列2", data2)

# 设置全局配置项
line_chart.set_global_opts(
    title_opts=opts.TitleOpts(title="随机数据折线图", subtitle="生成日期：2025年07月24日"),
    tooltip_opts=opts.TooltipOpts(trigger="axis", axis_pointer_type="cross"),
    toolbox_opts=opts.ToolboxOpts(
        feature=opts.ToolBoxFeatureOpts(
            save_as_image=opts.ToolBoxFeatureSaveAsImageOpts(type_="png"),
            data_view=opts.ToolBoxFeatureDataViewOpts(),
            magic_type=opts.ToolBoxFeatureMagicTypeOpts(type_=["line", "bar"]),
        )
    ),
    xaxis_opts=opts.AxisOpts(type_="category", boundary_gap=False),
    yaxis_opts=opts.AxisOpts(type_="value", min_=0, max_=250),
    datazoom_opts=[opts.DataZoomOpts(), opts.DataZoomOpts(type_="inside")]
)

# 设置系列配置项
line_chart.set_series_opts(
    label_opts=opts.LabelOpts(is_show=False),
    linestyle_opts=opts.LineStyleOpts(width=2),
)

# 渲染图表到HTML文件
line_chart.render("random_line_chart.html")

print("折线图已生成，文件名为：random_line_chart.html")