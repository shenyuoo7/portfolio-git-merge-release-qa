# 代码合并审批与目标提交一致性验证系统

对照 Gitea 的合并请求、审批历史与目标提交验证分支保护规则。系统分别回答该请求是否具备合入条件、平台是否按规则放行，以及实际合入的提交是否正确。

**[查看核心源码 · `merge_acceptance.py`](portfolio/merge_acceptance.py)**

## 快速运行

在本仓库根目录运行。环境要求：Python 3.11 或更高版本。

```sh
python portfolio/merge_acceptance.py
```

## 验证范围

本地回放 4 组合并记录，正常合并、审批不足被拦、分支冲突被拦三组符合预期。第四组虽已获批且显示合并成功，实际提交与目标不符，判为失败。

[输入格式、接口说明与更多用法](portfolio/README.md)

## 接口与来源

本仓库包含 gitea 工程快照，本页介绍的实现位于 `portfolio/`。[原工程说明](README.upstream.md) · [来源与对应版本](portfolio/UPSTREAM.md)
