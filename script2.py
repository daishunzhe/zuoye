def student_grade_system():
    students = []
    subjects = ["语文", "数学", "英语"]

    while True:
        print("\n===== 学生成绩管理系统 =====")
        print("1. 录入学生成绩")
        print("2. 查询学生信息")
        print("3. 全班成绩统计")
        print("4. 退出系统")
        choice = input("请输入选项(1-4): ")

        # 1. 录入成绩
        if choice == "1":
            print("\n--- 录入学生成绩 ---")
            stu_id = input("请输入学号: ")

            # 学号去重校验
            id_exist = False
            for s in students:
                if s["id"] == stu_id:
                    id_exist = True
                    break
            if id_exist:
                print("错误：该学号已存在，无法重复录入")
                continue

            name = input("请输入姓名: ")
            scores = {}
            input_valid = True

            for sub in subjects:
                try:
                    score = float(input(f"请输入{sub}成绩: "))
                    if 0 <= score <= 100:
                        scores[sub] = score
                    else:
                        print("成绩需在0-100之间，录入终止")
                        input_valid = False
                        break
                except ValueError:
                    print("输入无效，请输入数字，录入终止")
                    input_valid = False
                    break

            if input_valid:
                students.append({"name": name, "id": stu_id, "scores": scores})
                print(f"✅ 学生{name}成绩录入成功")

        # 2. 查询单个学生
        elif choice == "2":
            print("\n--- 查询学生信息 ---")
            if not students:
                print("暂无学生数据")
                continue

            query_id = input("请输入要查询的学号: ")
            target = None
            for s in students:
                if s["id"] == query_id:
                    target = s
                    break

            if not target:
                print("未找到该学生")
            else:
                print(f"\n姓名：{target['name']}  学号：{target['id']}")
                total = 0
                for sub, sc in target["scores"].items():
                    print(f"{sub}：{sc}分")
                    total += sc
                avg = total / len(target["scores"])
                print(f"个人平均分：{avg:.2f}分")

        # 3. 全班统计（平均分、最高分、最低分）
        elif choice == "3":
            print("\n--- 全班成绩统计 ---")
            if not students:
                print("暂无学生数据")
                continue

            print(f"全班总人数：{len(students)}人")
            for sub in subjects:
                # 提取当前科目所有成绩
                sub_scores = [s["scores"][sub] for s in students]
                avg = sum(sub_scores) / len(sub_scores)
                max_sc = max(sub_scores)
                min_sc = min(sub_scores)
                print(f"\n{sub}：")
                print(f"  平均分：{avg:.2f}分")
                print(f"  最高分：{max_sc}分")
                print(f"  最低分：{min_sc}分")

        elif choice == "4":
            print("退出系统，再见！")
            break
        else:
            print("无效选项，请重新输入")
student_grade_system()