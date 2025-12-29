# merge_mass_intens.R
# -----------------------------------------------------------------------
# 说明：该脚本由 Python 调度器调用，通过命令行参数接收 8 个外部变量。
# 所有的路径拼接、文件夹创建、文件名规则均由 Python 在调用前预处理完成。
# -----------------------------------------------------------------------

args <- commandArgs(trailingOnly = TRUE)

# 确保接收到了完整的 8 个参数
if (length(args) < 8) {
  stop("参数不足：R 脚本需要 8 个位置参数。")
}

# 变量映射：直接接收 Python 构造好的完整路径
var_dir_path               <- args[1]  # 输入 CSV 目录路径
var_output_mass_intensity  <- args[2]  # 合并强度表输出路径
var_output_mass_elements   <- args[3]  # 元素组成表输出路径
var_group_file             <- args[4]  # 分组文件路径
var_calculate_indices      <- as.logical(args[5]) # 是否计算分子指数 (逻辑值)
var_output_indices_file    <- args[6]  # 指数结果输出路径
var_output_indices_summary <- args[7]  # 指数统计输出路径
var_output_sample_summary  <- args[8]  # 样本汇总输出路径

# 加载算法包
library(domnet)

# 执行核心算法
tryCatch({
  result <- merge_mass_intensity(
    dir_path               = var_dir_path,
    output_mass_intensity  = var_output_mass_intensity,
    output_mass_elements   = var_output_mass_elements,
    group_file             = var_group_file,
    calculate_indices      = var_calculate_indices,
    output_indices_file    = var_output_indices_file,
    output_indices_summary = var_output_indices_summary,
    output_sample_summary  = var_output_sample_summary
  )
  
  # 打印成功标识，供 Python 捕获
  cat("SUCCESS")
  
}, error = function(e) {
  # 捕获 R 运行错误并返回
  message("R Runtime Error: ", e$message)
  quit(status = 1)
})