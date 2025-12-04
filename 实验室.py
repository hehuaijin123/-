import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['SimHei', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False

# 创建图形
fig, ax = plt.subplots(1, 1, figsize=(14, 10))
ax.set_xlim(0, 10)
ax.set_ylim(0, 8)
ax.set_aspect('equal')
ax.grid(True, linestyle='--', alpha=0.7)
ax.set_xlabel('X 轴 (米)', fontsize=12)
ax.set_ylabel('Y 轴 (米)', fontsize=12)
ax.set_title('长三角新锐菁英实践计划 - 展示厅平面布局图', fontsize=16, fontweight='bold', pad=20)

# ========== 1. 绘制墙体与空间轮廓 ==========
room_rect = patches.Rectangle((0, 0), 10, 8, linewidth=3,
                               edgecolor='#2C3E50', facecolor='#F8F9FA', alpha=0.5)
ax.add_patch(room_rect)

# ========== 2. 绘制主要功能区 ==========
# 2.1 主入口大门 (1-3, 8)
door_width = 2
main_door = patches.Rectangle((1, 7.8), door_width, 0.2, linewidth=2,
                         edgecolor='#C62828', facecolor='#FFEBEE', alpha=0.9, zorder=10)
ax.add_patch(main_door)
ax.annotate('主入口', xy=(2, 7.9), xytext=(2, 8.2),
            arrowprops=dict(arrowstyle="->", color='#C62828', lw=1.5),
            ha='center', fontsize=11, fontweight='bold', color='#C62828')

# 2.2 南侧门 (10, 2-3)
side_door = patches.Rectangle((9.8, 2), 0.2, 1, linewidth=2,
                         edgecolor='#C62828', facecolor='#FFEBEE', alpha=0.9, zorder=10)
ax.add_patch(side_door)
ax.annotate('南侧门', xy=(9.9, 2.5), xytext=(10.1, 2.5),
            arrowprops=dict(arrowstyle="->", color='#C62828', lw=1.5),
            ha='center', fontsize=11, fontweight='bold', color='#C62828')

# 2.3 品牌墙+导览屏 (紧贴西墙)
brand_wall = patches.Rectangle((0, 5), 2, 1, linewidth=2,
                               edgecolor='#1565C0', facecolor='#E3F2FD', alpha=0.8, zorder=5)
ax.add_patch(brand_wall)
screen = patches.Rectangle((0.8, 5.2), 0.8, 0.6, linewidth=1,
                           edgecolor='#1A237E', facecolor='#0D47A1', alpha=0.9, zorder=6)
ax.add_patch(screen)
ax.annotate('品牌文化墙', xy=(1, 5.5), xytext=(1, 6.7),
            arrowprops=dict(arrowstyle="->", color='#1565C0', lw=1.5),
            ha='center', fontsize=11, fontweight='bold', color='#1565C0')

# 2.4 茶水间 (紧贴西墙)
tea_room = patches.Rectangle((0, 0), 2, 5, linewidth=2,
                             edgecolor='#2E7D32', facecolor='#E8F5E9', alpha=0.7, zorder=5)
ax.add_patch(tea_room)
water_dispenser = patches.Rectangle((0.5, 2), 1, 0.5, linewidth=1,
                                    edgecolor='#4CAF50', facecolor='#C8E6C9', alpha=0.9, zorder=6)
ax.add_patch(water_dispenser)
ax.annotate('茶水间', xy=(1, 2.5), xytext=(1, -0.5),
            arrowprops=dict(arrowstyle="->", color='#2E7D32', lw=1.5),
            ha='center', fontsize=11, fontweight='bold', color='#2E7D32')

# 2.5 投影区域
projection_area = patches.Rectangle((3, 7), 7, 1, linewidth=2,
                                    edgecolor='#6A1B9A', facecolor='#F3E5F5', alpha=0.6, zorder=5)
ax.add_patch(projection_area)
screen_proj = patches.Rectangle((6.5, 7.2), 1, 0.6, linewidth=1,
                                edgecolor='#4A148C', facecolor='#AB47BC', alpha=0.8, zorder=6)
ax.add_patch(screen_proj)
ax.annotate('投影区', xy=(6.5, 7.5), xytext=(6.5, 6.5),
            arrowprops=dict(arrowstyle="->", color='#6A1B9A', lw=1.5),
            ha='center', fontsize=11, fontweight='bold', color='#6A1B9A')

# 2.6 会议桌 (已北移1米)
meeting_table = patches.Rectangle((6, 4), 2, 1, linewidth=2,
                                  edgecolor='#4E342E', facecolor='#D7CCC8', alpha=0.8, zorder=5)
ax.add_patch(meeting_table)

# 座椅布局
chair_radius = 0.08
chair_color = '#5D4037'

# 左侧：2个座椅
left_chair_positions = [(5.8, 4.25), (5.8, 4.75)]
for pos in left_chair_positions:
    chair = patches.Circle(pos, chair_radius, facecolor=chair_color, alpha=0.9, zorder=6)
    ax.add_patch(chair)

# 右侧：2个座椅
right_chair_positions = [(8.2, 4.25), (8.2, 4.75)]
for pos in right_chair_positions:
    chair = patches.Circle(pos, chair_radius, facecolor=chair_color, alpha=0.9, zorder=6)
    ax.add_patch(chair)

# 下方：4个座椅
bottom_chair_positions = [(6.3, 3.8), (6.7, 3.8), (7.3, 3.8), (7.7, 3.8)]
for pos in bottom_chair_positions:
    chair = patches.Circle(pos, chair_radius, facecolor=chair_color, alpha=0.9, zorder=6)
    ax.add_patch(chair)

ax.annotate('会议桌', xy=(7, 4.5), xytext=(8.3, 4.5),
            arrowprops=dict(arrowstyle="->", color='#4E342E', lw=1.5),
            ha='center', fontsize=11, fontweight='bold', color='#4E342E')

# 2.7 落地收纳区 (修改：往西移动1米，从5-9改为4-8)
storage_area = patches.Rectangle((4, 0), 4, 1, linewidth=2,  # x从4开始
                                 edgecolor='#EF6C00', facecolor='#FFF3E0', alpha=0.7, zorder=5)
ax.add_patch(storage_area)
# 书架示意
shelf1 = patches.Rectangle((4.5, 0.2), 0.8, 0.6, linewidth=1,
                           edgecolor='#BF360C', facecolor='#FFAB91', alpha=0.8, zorder=6)
shelf2 = patches.Rectangle((6.5, 0.2), 0.8, 0.6, linewidth=1,
                           edgecolor='#BF360C', facecolor='#FFAB91', alpha=0.8, zorder=6)
ax.add_patch(shelf1)
ax.add_patch(shelf2)
ax.annotate('收纳区', xy=(6, 0.5), xytext=(6, 1.8),
            arrowprops=dict(arrowstyle="->", color='#EF6C00', lw=1.5),
            ha='center', fontsize=11, fontweight='bold', color='#EF6C00')

# 2.8 空调区域
ac_area = patches.Rectangle((9, 0), 1, 1, linewidth=2,
                            edgecolor='#00695C', facecolor='#E0F2F1', alpha=0.7, zorder=5)
ax.add_patch(ac_area)
ax.annotate('空调', xy=(9.5, 0.5), xytext=(9.5, 1.8),
            arrowprops=dict(arrowstyle="->", color='#00695C', lw=1.5),
            ha='center', fontsize=11, fontweight='bold', color='#00695C')

# ========== 3. 新增装饰与功能元素 ==========
# 3.1 盆栽
plant_positions = [
    (0.5, 6.5), (2.5, 7.5), (9.5, 6.5),
    (9.5, 3.5), (5.5, 1.5), (2.5, 0.5),
]

for x, y in plant_positions:
    plant = patches.Circle((x, y), 0.15, facecolor='#2E7D32', alpha=0.9, zorder=7)
    ax.add_patch(plant)
    pot = patches.Rectangle((x-0.1, y-0.2), 0.2, 0.1, facecolor='#795548', alpha=0.8, zorder=6)
    ax.add_patch(pot)

# 3.2 讨论白板
whiteboard = patches.Rectangle((3, 4), 1, 1.5, linewidth=1.5,
                               edgecolor='#37474F', facecolor='#FAFAFA', alpha=0.9, zorder=5)
ax.add_patch(whiteboard)
ax.annotate('白板', xy=(3.5, 4.75), xytext=(3.5, 6),
            arrowprops=dict(arrowstyle="->", color='#37474F', lw=1),
            ha='center', fontsize=10, color='#37474F')

# 3.3 地毯区域
carpet = patches.Rectangle((5.8, 3.8), 2.4, 1.4, linewidth=1,
                           edgecolor='#8D6E63', facecolor='#A1887F', alpha=0.3, zorder=4)
ax.add_patch(carpet)

# 3.4 墙面装饰画
painting_positions = [(4, 6.5), (8, 6.5), (4, 2.5)]
for x, y in painting_positions:
    painting = patches.Rectangle((x, y), 0.5, 0.3, linewidth=1,
                                 edgecolor='#5D4037', facecolor='#FFECB3', alpha=0.8, zorder=5)
    ax.add_patch(painting)

# 3.5 垃圾桶
trash1 = patches.Circle((1.5, 4.5), 0.07, facecolor='#757575', alpha=0.8, zorder=6)
trash2 = patches.Circle((7, 3.5), 0.07, facecolor='#757575', alpha=0.8, zorder=6)
ax.add_patch(trash1)
ax.add_patch(trash2)

# 3.6 插座标识
socket_positions = [(3.2, 7.2), (8.5, 7.2), (6.5, 3.5), (7.5, 3.5), (5.5, 0.5), (7.5, 0.5)]
for x, y in socket_positions:
    socket = patches.Circle((x, y), 0.04, facecolor='#FFD600', alpha=1, zorder=7)
    ax.add_patch(socket)

# ========== 4. 功能流线 ==========
flow_lines = [
    ((2, 7.8), (2, 6.0), '#FF5722', '入口→品牌墙'),
    ((2, 5.0), (7, 4.5), '#4CAF50', '品牌墙→会议桌'),
    ((1.5, 2.5), (6.5, 4.0), '#2196F3', '茶水间→会议桌'),
    ((7, 4.0), (6.5, 7.0), '#9C27B0', '会议桌→投影区'),
    ((9.9, 2.5), (7, 3.5), '#FF9800', '南侧门→会议区'),
]

for start, end, color, label in flow_lines:
    ax.annotate('', xy=end, xytext=start,
                arrowprops=dict(arrowstyle='->', color=color, lw=2, alpha=0.7, shrinkA=5, shrinkB=5))
    mid_x = (start[0] + end[0]) / 2
    mid_y = (start[1] + end[1]) / 2
    ax.text(mid_x, mid_y+0.1, label, fontsize=9, color=color,
            bbox=dict(boxstyle="round,pad=0.2", facecolor='white', alpha=0.9))

# ========== 5. 尺寸标注 ==========
def add_dimension(x1, x2, y, text):
    ax.plot([x1, x1], [y-0.1, y+0.1], 'k-', lw=1)
    ax.plot([x2, x2], [y-0.1, y+0.1], 'k-', lw=1)
    ax.plot([x1, x2], [y, y], 'k-', lw=1, alpha=0.5)
    ax.text((x1+x2)/2, y+0.1, text, ha='center', va='bottom', fontsize=9)

add_dimension(0, 10, -0.3, '10米')
add_dimension(-0.3, -0.3, 0, '8米')
ax.plot([-0.2, 0], [0, 0], 'k-', lw=1)
ax.plot([-0.2, 0], [8, 8], 'k-', lw=1)

# ========== 6. 图例 ==========
from matplotlib.patches import Patch

legend_elements = [
    Patch(facecolor='#FFEBEE', edgecolor='#C62828', alpha=0.9, label='入口大门'),
    Patch(facecolor='#E3F2FD', edgecolor='#1565C0', alpha=0.8, label='品牌墙'),
    Patch(facecolor='#E8F5E9', edgecolor='#2E7D32', alpha=0.7, label='茶水间'),
    Patch(facecolor='#F3E5F5', edgecolor='#6A1B9A', alpha=0.6, label='投影区'),
    Patch(facecolor='#D7CCC8', edgecolor='#4E342E', alpha=0.8, label='会议桌'),
    Patch(facecolor='#FFF3E0', edgecolor='#EF6C00', alpha=0.7, label='收纳区'),
    Patch(facecolor='#2E7D32', edgecolor='#1B5E20', alpha=0.9, label='盆栽'),
    Patch(facecolor='#FAFAFA', edgecolor='#37474F', alpha=0.9, label='白板'),
]

ax.legend(handles=legend_elements, loc='upper left', bbox_to_anchor=(1.01, 1),
          fontsize=10, title='功能区图例', title_fontsize=11, ncol=1)

plt.tight_layout()
plt.savefig('final_conference_room_layout.png', dpi=300, bbox_inches='tight')
plt.show()

print("最终平面布局图已保存为 'final_conference_room_layout.png'")
print("主要修改:")
print("1. 落地收纳区:  (x坐标从5改为4)")
print("2. 移除不必要的文字说明，保留核心标注")