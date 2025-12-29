# classify_molform.R
args <- commandArgs(trailingOnly = TRUE)

if (length(args) < 3) {
  stop("参数不足：classify_molform 需要 3 个位置参数。")
}

# 变量映射
var_before      <- args[1]  # 对应 before.csv 路径
var_after       <- args[2]  # 对应 after.csv 路径
var_output_file <- args[3]  # 对应输出 csv 路径

library(domnet)

tryCatch({
  result <- classify_MolForm(
    before      = var_before,
    after       = var_after,
    output_file = var_output_file
  )
  cat("SUCCESS")
}, error = function(e) {
  message("R Error (classify_MolForm): ", e$message)
  quit(status = 1)
})