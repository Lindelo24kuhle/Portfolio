package za.lindelo.marketpulse;

import static org.junit.jupiter.api.Assertions.*;
import java.util.List;
import org.junit.jupiter.api.Test;

class MarketIndicatorsTest {
    @Test void calculatesSimpleMovingAverage() {
        assertEquals(4.0, MarketIndicators.sma(List.of(1.0, 2.0, 3.0, 4.0, 5.0), 3), 0.0001);
    }
    @Test void calculatesRsiForRisingPrices() {
        assertEquals(100.0, MarketIndicators.rsi(List.of(1.0, 2.0, 3.0, 4.0), 3), 0.0001);
    }
    @Test void rejectsInsufficientHistory() {
        assertThrows(IllegalArgumentException.class, () -> MarketIndicators.sma(List.of(1.0, 2.0), 3));
    }
}