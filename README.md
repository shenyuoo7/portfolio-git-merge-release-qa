# 代码合并审批与目标提交一致性验证系统

对照 Gitea 的合并请求、审批历史与目标提交验证分支保护规则。系统分别回答该请求是否具备合入条件、平台是否按规则放行，以及实际合入的提交是否正确。

## 核验实际合入的提交

运行环境为 Python 3.11 或更高版本。

```sh
python portfolio/merge_acceptance.py
```

本地回放 4 组合并记录，正常合并、审批不足被拦、分支冲突被拦三组符合预期。第四组虽已获批且显示合并成功，实际提交与目标不符，判为失败。

## 实现与文档

- [查看核心源码 · merge_acceptance.py](portfolio/merge_acceptance.py)
- [Gitea 业务实现](services/pull/merge.go)
- [接口、输入格式与示例](portfolio/README.md)

## 开源组件与许可

Gitea 提供代码托管与合并审批。 [Gitea 固定版本](https://github.com/go-gitea/gitea/tree/0aafa878e51fac30c4801e6659c4aa88d93708ce) · [构建文档](README.upstream.md) · [许可说明](LICENSE)
