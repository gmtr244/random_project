use std::env;

fn simulate(power: i32, defense: i32) -> String {
    let boss_power = 70;
    let your_score = power * 2 + defense;
    if your_score >= boss_power {
        format!("Victory! score={} boss={}", your_score, boss_power)
    } else {
        format!("Defeat! score={} boss={}", your_score, boss_power)
    }
}

fn main() {
    let args: Vec<String> = env::args().collect();
    let power: i32 = args.get(1).and_then(|s| s.parse().ok()).unwrap_or(30);
    let defense: i32 = args.get(2).and_then(|s| s.parse().ok()).unwrap_or(10);
    println!("{}", simulate(power, defense));
}

#[cfg(test)]
mod tests {
    use super::simulate;

    #[test]
    fn wins_with_good_stats() {
        assert!(simulate(35, 10).starts_with("Victory"));
    }

    #[test]
    fn loses_with_low_stats() {
        assert!(simulate(20, 10).starts_with("Defeat"));
    }
}
