package acca.fixture;

import static org.junit.Assert.assertEquals;

import org.junit.Test;

public class CalculatorTest {
    @Test
    public void addsNumbers() {
        assertEquals(5, new Calculator().add(2, 3));
    }
}
