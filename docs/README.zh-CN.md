# Creative Studio

面向 Codex 的多语言设计技能工作流工具库，帮助用户通过自然语言选择设计流程，无需记忆每个 Skill 的名称。

## 原创贡献

Creative Director 按交付媒介与任务类型选择技能；固定版本安装器支持项目级与用户级安装；插件构建器记录上游 Git blob 并验证包完整性。项目不声称拥有四个上游设计技能的著作权，也不保证任何宿主一定会自动调用技能。

## 安装

需要 Python 3、Git、具备 Skill 支持的 Codex 环境及安装期间的 GitHub 网络访问。先审查上游来源及许可证。

```sh
python3 scripts/install-skills.py --user
python3 scripts/install-skills.py --user --check
```

仅用于当前项目时去掉 --user。手机版用户应先准备并保存云端环境，再开新任务验证实际技能路径。可参考 [全局指令](global-instructions.md) 和 [路由测试](router-smoke-tests.md)。

## 状态与限制

目前属于早期项目。安装成功、模型选择、读取技能、运行工具和最终输出验证是不同的证据，不可互相替代。社区使用情况尚未建立；不宣称跨所有宿主可靠自动调用。公开候选仅包含原创源码与版本锁定清单，不包含第三方完整包。更多见 [验证记录](verification.md) 和 [第三方声明](../THIRD_PARTY_NOTICES.md)。

独立社区项目，非 OpenAI 官方产品。

原创部分采用 [MIT 许可证](../LICENSE)。离线回归测试：`python3 -m unittest discover -s tests -v`。测试使用模拟技能和临时目录，不代表真实上游安装或模型调度成功。
