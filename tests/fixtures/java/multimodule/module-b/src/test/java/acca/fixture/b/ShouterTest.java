package acca.fixture.b;

import static org.junit.jupiter.api.Assertions.assertEquals;

import org.junit.jupiter.api.Test;

class ShouterTest {
    @Test
    void shouts() {
        assertEquals("HELLO, ADA", new Shouter().shout("Ada"));
    }
}
