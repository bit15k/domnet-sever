# match_reactions.R
# -----------------------------------------------------------------------
# 说明：该脚本由 Python 调度器调用，通过命令行参数接收 5 个外部变量。
# -----------------------------------------------------------------------

args <- commandArgs(trailingOnly = TRUE)

# 确保接收到了完整的 5 个参数
if (length(args) < 5) {
  stop("参数不足：match_reactions 需要 5 个位置参数。")
}

# 变量映射：完全由 Python 端构建并传入
var_file1               <- args[1]  # 对应 file1 (before.csv) 路径
var_file2               <- args[2]  # 对应 file2 (after.csv) 路径
var_reaction_delta_file <- args[3]  # 对应 reactions.csv 路径
var_out_dir             <- args[4]  # 对应输出目录 (output)
var_use_memory_db       <- as.logical(args[5]) # 对应 use_memory_db (TRUE/FALSE)

# 加载算法包
library(domnet)

# 执行算法
tryCatch({
  result <- match_reactions_by_intensity(
    file1               = var_file1,
    file2               = var_file2,
    reaction_delta_file = var_reaction_delta_file,
    out_dir             = var_out_dir,
    use_memory_db       = var_use_memory_db
  )
  
  # 打印成功标识供 Python 捕获
  cat("SUCCESS")
  
}, error = function(e) {
  # 错误捕获
  message("R Runtime Error (match_reactions): ", e$message)
  quit(status = 1)
})