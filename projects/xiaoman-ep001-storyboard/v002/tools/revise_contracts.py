"""Versioned director revision. Does not modify v001 or sibling projects."""
from pathlib import Path
import json,csv,copy,hashlib
BASE=Path(__file__).resolve().parents[1]; OLD=BASE.parent/'v001'
SRC=BASE/'source'; SRC.mkdir(exist_ok=True)
old=json.loads((OLD/'source/shot-contracts-v001.json').read_text(encoding='utf-8'))
by={s['id'].split('_SH')[1]:s for s in old}; shots=[]
def add(parent,key=None,sec=None,**updates):
    s=copy.deepcopy(by[parent]); old_id=s['id']; key=key or parent
    s['id']='EP001_SH'+key; s['parent_id']=old_id; s['version']='v002'; s['planned_seconds']=sec if sec is not None else s['planned_seconds']
    s['image']=None; s['drawing_status']='待绘/待修；合同不等于图像已完成'
    s['legacy_image']='../v001/output/partial-opening-9/frames/'+old_id+'.png' if list(by).index(parent)<9 else None
    s['status']='director-revision-unmeasured'; s['review']='not-approved'
    s['reference_case']='034 / PM-034；只借鉴反应、信息分配和动作状态，不移植剧情'
    s['purpose']=s['action']; s['audience_information']='本镜只呈现可见事件，不增加人物未知的新事实'
    s['approval_check']=s['continuity']; s['source_type']='继承v001或导演拆镜候选，非V010新增正文'
    s.update(updates); shots.append(s)

add('010',purpose='先让观众感到抵京路途，再由停步引出橱窗',approval_check='黄土可辨，鞋从行进到落稳；不新增夸张转脚')
add('020','015',4,camera='街侧中全景，固定，建立玻璃平面',action='小满在玻璃外停住；炭灰外套和软垫在玻璃内；猫包与靛蓝红带行李均在她同一侧',audio='鞋声延续，街声',expression='被外套吸引，尚未表态',eyeline='陈列外套',state_transition='停步后观察→伸手准备比肩线',purpose='先给人与物的位置，再切手与猫的近景',audience_information='小满与猫都在窗外，不能直接接触陈列物',continuity='空间提案：从街侧拍，玻璃内外分清；普通行李靠她右脚，猫包在其右侧；后续视角用位置图核对，不镜像翻转',cut_and_control='切手部时维持同一窗格、陈列外套与软垫位置',approval_check='一眼读懂玻璃分隔和两包位置',source_type='导演新增建立镜；未新增剧情事件')
add('020',purpose='以裁口观察体现手艺，再用手停表现价格压力')
add('030','030A',3,camera='猫包侧前近景，保留玻璃和内侧软垫方位',action='逗号在包内看向软垫，爪从身体旁抬起',audio='街声，不提前加撞击',state_transition='爪未抬→抬起未接触',purpose='先看欲望，再看限制',eyeline='玻璃内软垫',approval_check='猫全身归属包内；网在爪前；软垫远于网和玻璃')
add('030','030B',2,camera='前网局部近景，固定',action='爪垫抵住前网，前网轻微受力；到此停止',audio='网面轻响',state_transition='接近前网→抵网→保持',purpose='明确够不到，给小满下一镜反应动机',cut_and_control='剪在接触后；不要求本镜继续抬包、说话或碰到软垫',approval_check='爪不穿网、网不消失、猫不接触玻璃内物件')
add('040','040A',3,camera='侧中景，手、提手与猫包底同框',action='小满右手握稳提手，将猫包从地面提起一点；行李仍在右脚旁',audio='提手受力和衣料轻响',expression='注意到逗号的动作',eyeline='提手与逗号',state_transition='包底接地→提手受力→包底离地→短暂停稳',purpose='把持握与表情分开验证',continuity='同一猫包、猫始终在内；行李不随猫包提起；右手持握不跳侧',approval_check='包底离地前握稳；不穿手、不漂浮，重量可读')
add('040','040B',3,camera='中近景，小满与玻璃，保持原轴线',action='她看逗号轻问，转向玻璃挺腰，让倒影肩线与内侧外套视觉重合',audio='小满「你也看上了？」',state_transition='看猫→说话→看倒影肩线',purpose='让猫包动作得到人的回应，再建立短暂愿望',continuity='沿用右手提包，之后放回原右侧；奶白风衣不变成炭灰陈列外套',approval_check='人物不换装；倒影与人物可区分；需另补转向起止姿势')
add('040','040C',2,camera='包底与右手近景，保持原地面方向',action='她把猫包放回右侧地面；包底先落稳，右手再松开提手',audio='包底落地，随后手机振动可先入',expression='不适用，手部动作',eyeline='包底',state_transition='右手提包→包底接地→右手松开',purpose='交代承托和空手状态，使后续手机操作可接',continuity='同一猫包落回原位置；靛蓝红带行李仍在右脚旁；猫包不旋转换门面',cut_and_control='如保留SH045拍照，手机振动延后至其末；不采用拍照则接SH050',approval_check='松手前已落稳，后续打字时右手已空；猫仍在闭合网内')
add('045',purpose='为EP004照片提供来源，保持为可选补镜',approval_check='可删；删除须同步EP004照片依赖，不能无来源调出照片')
for k in ['050','060','070']: add(k)
add('080',purpose='价签不只报价格，用其触发“整布按废料卖”的价值冲突',cut_and_control='母亲电话和拖桌声带入旧铺；回忆依据主观联想，不能误读为此刻北京同地',audience_information='观众开始理解小满对“值不值”的私人理由')
add('090',purpose='建立母亲左、小满右、收布人后右的回忆轴线',state_transition='整匹花布与秤入画→母亲抚平同一折角',continuity='回忆母亲低髻/蓝开衫/浅围裙；小满浅色工作上衣为待确认服装提案，非赴京C风衣；未裁布匹与桌上其他布分别编号',approval_check='桌、秤、三人位置及整匹布归属可读；没有把布生成衣服')
add('100','100A',6,camera='桌侧小满中近景；母亲在画面左缘',action='小满双手从下方托住未裁的整匹花布，向母亲质问',audio='小满「这还没动过呢，怎么跟边角一个价？」',expression='不服，急于保护手艺的价值',eyeline='母亲',state_transition='抱稳整匹布→抬眼质问',purpose='先看到她保护什么，再听见伤人的话',continuity='P-FABRIC-UNUSED为同一矩形整匹布；双手托底，收布人不接手',approval_check='双手支撑成立，未裁布形态与花纹不变；台上另有布供母亲抚平')
add('100','100B',3,camera='母亲侧中近景，手和布折角同框',action='母亲看向小满，示意先把布搬下来；手继续抚平桌上另一匹布',audio='母「先搬下来。」',expression='疲惫克制，尚未被后一句刺痛',eyeline='小满手中的布',state_transition='仍抚布→说出一句平实回应',purpose='在冲突升级前给母亲自己的立场与节奏',continuity='母亲右手接触桌上布，不接小满手里的整匹布',approval_check='不能提前停手或提前哭泣；两匹布身份分开')
add('110','105',5,camera='小满反打近景，维持桌边轴线',action='小满仍抱布，说出重话；说完才开始意识到越界',audio='小满「这价也卖，您做多少年都一样。」',expression='急躁冒出→说完微僵',eyeline='母亲',state_transition='语气冲出→句尾收不回',purpose='让重话成为停手的明确原因',cut_and_control='句尾切母亲手；不在本镜插入收布人抢戏',approval_check='没有把本句和停手后悔全塞在同一表演瞬间')
add('110','110A',2,camera='母亲手与折角特写，固定',action='母亲原本抚布的右手停在同一个折角上，指腹仍贴布',audio='小满上句尾音可延入，随后留环境声',expression='只拍手，身体反应克制',eyeline='不适用',state_transition='抚平→冻结，接触点不离开',purpose='用动作中断表现被刺痛',cut_and_control='接上100B正在抚布的动作；不是手抓起布或把布丢掉',approval_check='同一手、同一折角、连续位置；保留短暂静止')
add('110','110B',3,camera='母亲近景，背景收布人失焦',action='母亲眼神短暂垂下，嘴闭住，手维持停止',audio='无新台词；布铺底声',expression='受伤但忍住，不责骂、不微笑、不夸张流泪',eyeline='小满→布',state_transition='接收重话→压下反应',purpose='让观众感到母亲的受伤，不用解释台词',audience_information='观众能读出伤害，小满随后才用目光确认',approval_check='参考身份与当下受伤表情兼容；不能复用母版的笑脸')
add('110','115',3,camera='小满近景，结尾可回双人中景',action='小满仍抱同一布匹，嘴唇动一下却没收回重话；收布人只在背景抬眼',audio='无新台词；停顿后接母亲电话呼唤',expression='后悔刚浮上来，未完成道歉',eyeline='母亲停手处→母亲脸→垂下',state_transition='欲言→停住；末姿势保留两人距离',purpose='把后悔留在未说出口的动作中，为北京留布请求铺垫',cut_and_control='不能新增道歉台词或母女和解；本镜可需两个关键姿势，非一幅图完成',approval_check='双手仍承托同一布匹；没有通过新台词提前解决冲突')
add('120',purpose='用同一电话底声和原机位返回北京，避免回忆时空混乱')
add('130',purpose='留布是对伤话的补救，也是对未来的未完成承诺',expression='诚恳克制，不演成事业成功的宣言')
for k in ['140','150','160']: add(k)
add('170','170A',3,camera='车篮与包底侧近景，车静止',action='猫包放入前篮，底部得到承托；行李固定在后架的状态另镜确认',audio='包底轻触篮底',state_transition='包在手中→底部完全受托→手准备离开',purpose='看清承托，避免把挂把晃动当固定完成',approval_check='车篮尺寸与包底匹配；猫和前网不消失；单帧不证明负重通过')
add('170','170B',2,camera='车侧中景，前篮与后架同框',action='她确认固定，松手后两包保持原位，再扶把',audio='扣具声、车把轻响',state_transition='有手扶包→松手不动→手到车把',purpose='交代两件物料随行身份，为骑行接续',approval_check='前篮猫包、后架靛蓝红带包；手离开后不能漂移；固定件须实测')
for k in ['180','190','200']: add(k)
add('210','205',4,camera='门前侧中全景，地面与双包同框',action='省略部分卸行李过程：车已停稳靠墙，靛蓝红带包已在脚旁；她将右手的猫包放在行李同侧',audio='包底落地、手离开提手',expression='忙着核对住处，尚不知道失效',eyeline='落包位置→门牌',state_transition='行李已落地，猫包在手→猫包底接地→松提手',purpose='桥接车上两包到门前两包，给后续近景可追溯的位置',continuity='剪辑省略不是连续卸两包；猫包前网朝可见侧、包口闭合；后续两包留在同一位置',cut_and_control='明确时间省略，不伪装成无剪辑连续搬运；不新增陌生人搬包',approval_check='两包身份、支撑和摆放可读，松手前包底已接地',source_type='导演新增桥接动作候选，明确省略部分卸包过程')
add('210','210A',3,camera='门锁近景，门缝保持关闭',action='门锁占画面，门牌边缘可辨，住处没有开门',audio='街声变疏，暂无解释',expression='不适用',eyeline='门锁',state_transition='锁闭保持',purpose='先给阻力的物证，再给人物反应',approval_check='门不自开、锁不跳变、号码与地图后期一致')
add('210','210B',3,camera='小满中近景，锁门背景与脚旁双包保持位置',action='她再看锁，拿手机拨原联系人',audio='拨号接通声',expression='疑惑，尚未确认不能住',eyeline='锁→手机→门',state_transition='看到锁→选择核实→拨号',purpose='反应带出行动，不提前演绝望',approval_check='不是换门；手机保持同一机型，接听固定左手左耳')
add('220',purpose='已到门口与今天不能住直接相撞，给“我到门口了”后的反应留时间')
add('230','230A',3,camera='手机插入，手与原门边同框',action='原订单显示退款，联系结束',audio='提示音后短暂停顿',expression='画外',eyeline='退款通知',state_transition='通话结束→退款出现',purpose='确认这次约定确实失效，而非暂时无人应门',approval_check='原订单对应，金额未知，准确UI后期；不伪造平台品牌')
add('230','230B',3,camera='小满近景，目光指向同一门牌',action='她抬眼再核门牌，确认没有走错；猫叫一声让她回到眼前',audio='街声，逗号叫一声',expression='失落但收住，不夸张哭泣',eyeline='手机→门牌→猫包',state_transition='怀疑地址→确认→重新行动',purpose='失望需要落点，再开始下一动作',approval_check='门牌位置和视线匹配，猫叫来源仍在脚旁猫包')
add('240','240A',5,camera='越肩手机近景',action='打开附近住处，给一家输入“两晚，一个人，一只猫”',audio='触屏声，无新增旁白',expression='疲惫地集中注意',eyeline='咨询窗口',state_transition='打开列表→选择→输入并发出',purpose='主角主动处理困境',approval_check='准确文字独立后期，手指输入动作另审；不先出现不能带宠物回复')
add('240','240B',3,camera='同侧中近景，手机在下方，双包位置不变',action='她等回复，又点下一家；停在仍未安顿的状态',audio='远街声，保留等待感',expression='没有答案，仍继续',eyeline='等待窗口→下一家',state_transition='发出→等待→继续询问',purpose='结尾留下行动中的困境，接EP002',approval_check='不出现已预订成功、进门或宠物限制提前回复')

t=0
for i,s in enumerate(shots):
    s['order']=i+1; s['start_seconds']=t; t+=s['planned_seconds']; s['end_seconds']=t
    s['upstream_shot']=shots[i-1]['id'] if i else None
    s['downstream_shot']=shots[i+1]['id'] if i+1<len(shots) else None
    if s['scene']=='A': s['reference_roles']=['XM-ID:身份，禁止镜像','XM-C:赴京衣装','SC01-MASTER:窗格/陈列/光线','CARRIER与CAT:包/猫身份','LUGGAGE:普通行李']
    elif s['scene']=='B': s['reference_roles']=['XM-ID:身份','MOTHER-ONLY:母亲身份服装，不继承笑容','BUYER-ONLY:收布人','旧铺位置图/布匹母版:待补；缺口不得当已锁定']
    elif s['scene']=='C': s['reference_roles']=['XM-ID与XM-C:主角','RIDE:车与前后承载位置','CARRIER-SCALE/CAT/LUGGAGE:双包与猫']
    else: s['reference_roles']=['XM-ID与XM-C:主角','DOOR:锁闭住处','CARRIER-SCALE/CAT/LUGGAGE:双包与猫','手机UI:后期准确文字']
    if s['id']=='EP001_SH205': s['scene']='D'; s['location']='失约住处门口／日1傍晚'; s['reference_roles']=['DOOR','CARRIER-SCALE','LUGGAGE','XM-ID','XM-C']
assert len({s['id'] for s in shots})==len(shots)
out=SRC/'shot-contracts-v002.json'; out.write_text(json.dumps(shots,ensure_ascii=False,indent=2),encoding='utf-8')
cols=['order','id','parent_id','scene','planned_seconds','start_seconds','end_seconds','camera','purpose','action','expression','audio','state_transition','approval_check','drawing_status']
with (SRC/'shot-list-v002.csv').open('w',encoding='utf-8-sig',newline='') as f:
    w=csv.DictWriter(f,fieldnames=cols,extrasaction='ignore'); w.writeheader(); w.writerows(shots)
lines=['# 《橱窗里的我》分镜修订 v002','',f'共{len(shots)}镜，纸上计划{t}秒。非对白实测、非锁片长。全部图像和动作须独立审查。','']
for s in shots:
    lines.extend([f"## {s['order']:02d} / {s['id']} / {s['start_seconds']:03d}–{s['end_seconds']:03d}s",'',f"- 镜头：{s['camera']}",f"- 任务：{s['purpose']}",f"- 动作：{s['action']}",f"- 表情/视线：{s['expression']} / {s['eyeline']}",f"- 对白/声音：{s['audio']}",f"- 起止：{s['state_transition']}",f"- 连续性：{s['continuity']}",f"- 验收：{s['approval_check']}",f"- 图像状态：{s['drawing_status']}；旧镜号仅为追溯：{s['parent_id']}",''])
(BASE/'SHOT-CONTRACTS-v002.md').write_text('\n'.join(lines),encoding='utf-8')
manifest={'source':'../v001/source/shot-contracts-v001.json','source_sha256':hashlib.sha256((OLD/'source/shot-contracts-v001.json').read_bytes()).hexdigest(),'new_shots':len(shots),'planned_seconds':t,'old_shots':25,'old_planned_seconds':160,'locked':False,'scope':'cinematic-lab standalone candidate; no sibling changes','all_new_drawings_complete':False}
(SRC/'revision-summary.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(manifest,ensure_ascii=False))
