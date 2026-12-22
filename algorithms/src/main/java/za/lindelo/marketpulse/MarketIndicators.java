package za.lindelo.marketpulse;

import java.util.List;

/** Pure Java technical indicators for educational market analysis. */
public final class MarketIndicators {
    private MarketIndicators() {}

    public static double sma(List<Double> prices, int period) {
        validate(prices, period);
        if (prices.size() < period) throw new IllegalArgumentException("Not enough prices for period " + period);
        double total = 0.0;
        for (int i = prices.size() - period; i < prices.size(); i++) total += prices.get(i);
        return total / period;
    }

    public static double rsi(List<Double> prices, int period) {
        validate(prices, period);
        if (prices.size() <= period) throw new IllegalArgumentException("RSI needs at least period + 1 prices");
        double gains = 0.0, losses = 0.0;
        for (int i = prices.size() - period; i < prices.size(); i++) {
            double change = prices.get(i) - prices.get(i - 1);
            if (change > 0) gains += change;
            else losses -= change;
        }
        if (losses == 0.0) return 100.0;
        double averageGain = gains / period;
        double averageLoss = losses / period;
        return 100.0 - (100.0 / (1.0 + averageGain / averageLoss));
    }

    private static void validate(List<Double> prices, int period) {
        if (prices == null || prices.isEmpty()) throw new IllegalArgumentException("Prices cannot be empty");
        if (period <= 0) throw new IllegalArgumentException("Period must be positive");
        if (prices.stream().anyMatch(p -> p == null || !Double.isFinite(p))) {
            throw new IllegalArgumentException("Prices must be finite numbers");
        }
    }
}