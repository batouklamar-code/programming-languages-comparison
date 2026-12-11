students :: [(String, Int)]
students = [("HANA", 85), ("SARA", 42), ("NOOR", 73), ("LINA", 48)]

passed :: [(String, Int)] -> [String]
passed records = [name | (name, score) <- records, score >= 50]

main :: IO ()
main = print (passed students)   -- ["HANA","NOOR"]
