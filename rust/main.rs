fn passed<'a>(records: &[(&'a str, u32)]) -> Vec<&'a str> {
    records
        .iter()
        .filter(|(_, score)| *score >= 50)
        .map(|(name, _)| *name)
        .collect()
}

fn main() {
    let students = [("HANA", 85), ("SARA", 42), ("NOOR", 73), ("LINA", 48)];
    println!("{:?}", passed(&students)); // ["HANA", "NOOR"]
}
